"""The CI filename shortener keeps bytecode names under the eCryptfs limit.

Fixtures use synthetic stems. The real generated module names are not embedded
here, so a checkout-wide replacement of those names cannot rewrite this test.
"""

import ast
import hashlib
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / ".github" / "scripts" / "shorten_module_filenames.py"


def load_script():
    spec = importlib.util.spec_from_file_location("shorten_module_filenames_script", str(SCRIPT))
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load %s" % SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def snapshot(root):
    items = {}
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root).as_posix()
        if path.is_file():
            items[rel] = (path.read_bytes(), path.stat().st_mtime_ns)
        else:
            items[rel] = None
    return items


def test_underscore_cut_stays_under_bytecode_limit():
    mod = load_script()
    # The cut lands on underscores, which are stripped so the hash is not
    # joined with "__". The bytecode name still has to stay <= 142 bytes.
    stem = ("ab_" * 80)[: mod.MAX_STEM_LENGTH + 15]
    assert len(stem) > mod.MAX_STEM_LENGTH
    shortened = mod.shortened_stem(stem)
    digest = hashlib.sha256(stem.encode("utf-8")).hexdigest()[: mod.HASH_HEX_LEN]
    assert shortened.endswith("_" + digest)
    assert not shortened.endswith("__" + digest)
    assert len(shortened) + len(".cpython-313t.pyc") <= 142
    assert shortened.isidentifier()


def test_length_rule_constants():
    mod = load_script()
    assert mod.BYTECODE_SUFFIX == ".cpython-313t.pyc"
    assert len(mod.BYTECODE_SUFFIX) == 17
    assert mod.MAX_BYTECODE_BYTES == 142
    assert mod.MAX_STEM_LENGTH == 142 - 17
    # A 126-character stem is 143 bytes with the free-threaded tag (over the
    # one-byte margin). A 125-character stem is exactly 142 and is kept.
    assert (mod.MAX_STEM_LENGTH + 1) + len(mod.BYTECODE_SUFFIX) == 143
    assert mod.MAX_STEM_LENGTH + len(mod.BYTECODE_SUFFIX) == 142


def test_shortens_over_long_modules_and_is_idempotent(tmp_path, capsys):
    mod = load_script()
    limit = mod.MAX_STEM_LENGTH
    outer = "o" * (limit + 20)
    inner = outer[: limit + 1]
    keep_125 = "b" * limit
    keep_120 = "c" * 120
    tiny = "tiny_mod"
    outside = "z" * (limit + 3)
    assert outer.startswith(inner)
    assert len(inner) == limit + 1
    assert len(keep_120) + len(".cpython-313t.pyc") == 137

    types_dir = tmp_path / "src" / "pkg" / "types"
    types_dir.mkdir(parents=True)
    (types_dir / ("%s.py" % outer)).write_text(
        "class OuterMarker:\n    pass\nTOKEN = '%s_extra'\n" % inner
    )
    (types_dir / ("%s.py" % inner)).write_text("class InnerMarker:\n    pass\n")
    (types_dir / ("%s.py" % keep_125)).write_text("class Keep125:\n    pass\n")
    (types_dir / ("%s.py" % keep_120)).write_text("class Keep120:\n    pass\n")
    (types_dir / ("%s.py" % tiny)).write_text("class Tiny:\n    pass\n")
    (types_dir / "__init__.py").write_text(
        "\n".join(
            [
                "from .%s import OuterMarker" % outer,
                "from .%s import InnerMarker" % inner,
                "from .%s import Keep125" % keep_125,
                "from .%s import Keep120" % keep_120,
                "from .%s import Tiny" % tiny,
                "from . import %s" % outer,
                "_dynamic = {'OuterMarker': '.%s', 'InnerMarker': '.%s'}" % (outer, inner),
                "decoy = '%s_extra'" % inner,
            ]
        )
        + "\n"
    )
    (tmp_path / "src" / "pkg" / "client.py").write_text(
        "from .types.%s import OuterMarker\nfrom .types.%s import Keep120\nimport pkg.types.%s as outer_mod\n"
        % (outer, keep_120, outer)
    )
    tests_dir = tmp_path / "tests"
    tests_dir.mkdir()
    (tests_dir / "test_consumer.py").write_text(
        "from pkg.types.%s import OuterMarker\nfrom pkg.types.%s import InnerMarker\n" % (outer, inner)
    )
    (tests_dir / ("%s.py" % outside)).write_text("from pkg.types.%s import OuterMarker\n" % outer)
    (tmp_path / "other.py").write_text("import pkg.types.%s\nfrom pkg.types.%s import Keep120\n" % (tiny, keep_120))
    (types_dir / "note.txt").write_text(outer + "\n")

    assert mod.shorten_module_filenames(tmp_path) == 0
    first = capsys.readouterr()
    assert "renamed" in first.out

    new_outer = mod.shortened_stem(outer)
    new_inner = mod.shortened_stem(inner)
    assert new_outer != new_inner
    for original, shortened in ((outer, new_outer), (inner, new_inner)):
        assert len(shortened) <= limit
        assert len(shortened) <= 126
        assert len(shortened) + len(".cpython-313t.pyc") <= 142
        digest = hashlib.sha256(original.encode("utf-8")).hexdigest()[: mod.HASH_HEX_LEN]
        assert shortened.endswith("_" + digest)
        assert original.startswith(shortened[: -(mod.HASH_HEX_LEN + 1)])
        assert (types_dir / ("%s.py" % shortened)).is_file()
        assert not (types_dir / ("%s.py" % original)).exists()

    assert (types_dir / ("%s.py" % keep_125)).is_file()
    assert (types_dir / ("%s.py" % keep_120)).is_file()
    assert (types_dir / ("%s.py" % tiny)).is_file()
    assert (tests_dir / ("%s.py" % outside)).is_file()
    assert (types_dir / "note.txt").read_text(encoding="utf-8") == outer + "\n"

    outer_source = (types_dir / ("%s.py" % new_outer)).read_text(encoding="utf-8")
    assert "class OuterMarker" in outer_source
    assert "%s_extra" % inner in outer_source
    assert "class InnerMarker" in (types_dir / ("%s.py" % new_inner)).read_text(encoding="utf-8")
    assert "class Keep125" in (types_dir / ("%s.py" % keep_125)).read_text(encoding="utf-8")
    assert "class Keep120" in (types_dir / ("%s.py" % keep_120)).read_text(encoding="utf-8")

    init_text = (types_dir / "__init__.py").read_text(encoding="utf-8")
    assert "from .%s import OuterMarker" % new_outer in init_text
    assert "from .%s import InnerMarker" % new_inner in init_text
    assert "from . import %s" % new_outer in init_text
    assert "'.%s'" % new_outer in init_text
    assert "'.%s'" % new_inner in init_text
    assert "from .%s import Keep125" % keep_125 in init_text
    assert "from .%s import Keep120" % keep_120 in init_text
    assert "from .%s import Tiny" % tiny in init_text
    assert "decoy = '%s_extra'" % inner in init_text

    client_text = (tmp_path / "src" / "pkg" / "client.py").read_text(encoding="utf-8")
    assert "from .types.%s import OuterMarker" % new_outer in client_text
    assert "import pkg.types.%s as outer_mod" % new_outer in client_text
    assert "from .types.%s import Keep120" % keep_120 in client_text

    consumer = (tests_dir / "test_consumer.py").read_text(encoding="utf-8")
    assert "from pkg.types.%s import OuterMarker" % new_outer in consumer
    assert "from pkg.types.%s import InnerMarker" % new_inner in consumer
    outside_text = (tests_dir / ("%s.py" % outside)).read_text(encoding="utf-8")
    assert "from pkg.types.%s import OuterMarker" % new_outer in outside_text
    other_text = (tmp_path / "other.py").read_text(encoding="utf-8")
    assert other_text == "import pkg.types.%s\nfrom pkg.types.%s import Keep120\n" % (tiny, keep_120)

    token = re.compile(r"\b(?:%s|%s)\b" % (re.escape(outer), re.escape(inner)))
    for path in tmp_path.rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        ast.parse(text, filename=str(path))
        assert token.search(text) is None

    frozen = snapshot(tmp_path)
    assert mod.shorten_module_filenames(tmp_path) == 0
    second = capsys.readouterr()
    assert second.out == ""
    assert second.err == ""
    assert snapshot(tmp_path) == frozen


def test_destination_collision_exits_nonzero_without_rewriting(tmp_path):
    mod = load_script()
    stem = "q" * (mod.MAX_STEM_LENGTH + 5)
    new_stem = mod.shortened_stem(stem)
    pkg = tmp_path / "src" / "pkg"
    pkg.mkdir(parents=True)
    original = "value = 1\n"
    blocker = "value = 2\n"
    (pkg / ("%s.py" % stem)).write_text(original)
    (pkg / ("%s.py" % new_stem)).write_text(blocker)
    (pkg / "use.py").write_text("from .%s import value\n" % stem)

    assert mod.shorten_module_filenames(tmp_path) == 1
    assert (pkg / ("%s.py" % stem)).read_text(encoding="utf-8") == original
    assert (pkg / ("%s.py" % new_stem)).read_text(encoding="utf-8") == blocker
    assert (pkg / "use.py").read_text(encoding="utf-8") == "from .%s import value\n" % stem


def test_duplicate_short_stem_exits_nonzero(tmp_path, monkeypatch):
    mod = load_script()
    monkeypatch.setattr(mod, "shortened_stem", lambda _stem: "x" * 10)
    pkg = tmp_path / "src" / "pkg"
    pkg.mkdir(parents=True)
    first = "a" * (mod.MAX_STEM_LENGTH + 2)
    second = "b" * (mod.MAX_STEM_LENGTH + 3)
    (pkg / ("%s.py" % first)).write_text("a = 1\n")
    (pkg / ("%s.py" % second)).write_text("b = 1\n")

    assert mod.shorten_module_filenames(tmp_path) == 1
    assert (pkg / ("%s.py" % first)).is_file()
    assert (pkg / ("%s.py" % second)).is_file()
    assert not (pkg / ("%s.py" % ("x" * 10))).exists()


def test_parse_failure_exits_nonzero_without_rewriting(tmp_path):
    mod = load_script()
    stem = "r" * (mod.MAX_STEM_LENGTH + 4)
    pkg = tmp_path / "src" / "pkg"
    pkg.mkdir(parents=True)
    (pkg / ("%s.py" % stem)).write_text("marker = 1\n")
    broken = "from .%s import marker\nthis is not valid python\n" % stem
    (pkg / "use.py").write_text(broken)

    assert mod.shorten_module_filenames(tmp_path) == 1
    assert (pkg / ("%s.py" % stem)).is_file()
    assert (pkg / "use.py").read_text(encoding="utf-8") == broken


def test_cli_rewrites_fixture_and_second_run_is_silent(tmp_path):
    mod = load_script()
    stem = "s" * (mod.MAX_STEM_LENGTH + 2)
    pkg = tmp_path / "src" / "pkg"
    pkg.mkdir(parents=True)
    (pkg / ("%s.py" % stem)).write_text("class Marker:\n    pass\n")
    (pkg / "use.py").write_text("from .%s import Marker\n" % stem)

    first = subprocess.run(
        [sys.executable, str(SCRIPT), str(tmp_path)],
        capture_output=True,
        text=True,
    )
    assert first.returncode == 0
    assert "renamed" in first.stdout
    new_stem = mod.shortened_stem(stem)
    assert (pkg / ("%s.py" % new_stem)).is_file()
    assert "from .%s import Marker" % new_stem in (pkg / "use.py").read_text(encoding="utf-8")
    assert len(new_stem) + len(".cpython-313t.pyc") <= 142

    frozen = snapshot(tmp_path)
    second = subprocess.run(
        [sys.executable, str(SCRIPT), str(tmp_path)],
        capture_output=True,
        text=True,
    )
    assert second.returncode == 0
    assert second.stdout == ""
    assert second.stderr == ""
    assert snapshot(tmp_path) == frozen


def test_cli_usage_and_collision_exit_nonzero(tmp_path):
    usage = subprocess.run(
        [sys.executable, str(SCRIPT), "one", "two"],
        capture_output=True,
        text=True,
    )
    assert usage.returncode != 0

    missing = subprocess.run(
        [sys.executable, str(SCRIPT), str(tmp_path / "missing")],
        capture_output=True,
        text=True,
    )
    assert missing.returncode != 0

    mod = load_script()
    stem = "t" * (mod.MAX_STEM_LENGTH + 6)
    pkg = tmp_path / "src" / "pkg"
    pkg.mkdir(parents=True)
    (pkg / ("%s.py" % stem)).write_text("value = 1\n")
    (pkg / ("%s.py" % mod.shortened_stem(stem))).write_text("value = 2\n")
    collision = subprocess.run(
        [sys.executable, str(SCRIPT), str(tmp_path)],
        capture_output=True,
        text=True,
    )
    assert collision.returncode != 0
    assert (pkg / ("%s.py" % stem)).is_file()


def test_tree_without_src_is_a_noop(tmp_path):
    mod = load_script()
    (tmp_path / "readme.py").write_text("x = 1\n")
    frozen = snapshot(tmp_path)
    assert mod.shorten_module_filenames(tmp_path) == 0
    assert snapshot(tmp_path) == frozen
