"""Rename generated modules whose bytecode filenames exceed the eCryptfs limit.

eCryptfs with filename encryption rejects names of about 143 bytes. Generated
``.py`` modules fit under that limit; CPython bytecode names do not. The
free-threaded cache tag is the longest suffix this script accounts for:

    stem + ".cpython-313t.pyc"

``.cpython-313t.pyc`` is 17 bytes. A module is renamed when that bytecode
name would be longer than 142 bytes (one byte of margin under the reported
~143 limit):

    len(stem) + 17 > 142
    len(stem) > 125

Equivalently, rename when ``len(stem) > MAX_STEM_LENGTH`` where
``MAX_STEM_LENGTH = 142 - 17 = 125``. A 126-character stem (a 129-byte
``.py`` filename) produces a 143-byte ``.cpython-313t.pyc`` and is renamed.
A 125-character stem produces a 142-byte bytecode name and is left alone.

The replacement stem keeps a readable prefix of the original stem, then ``_``
and the first 8 hex characters of the sha256 of the full original stem. The
new stem is at most 125 characters, so ``new_stem + ".cpython-313t.pyc"`` is
at most 142 bytes, and it is unique among modules renamed in the same run.
Only modules under ``src/`` are renamed. References to those stems are updated
in every ``.py`` file under the tree (absolute imports, relative imports, and
string literals such as Fern's lazy-import map). Replacement is whole-token
and longest-stem-first, so a shorter stem that is a prefix of a longer one is
not substituted inside the longer name, and PascalCase class identifiers are
not changed.

A second run finds no stem longer than 125 characters and does not rewrite or
rename anything. The default root is the repository root. Pass a path to run
against another tree (used by tests).
"""

from __future__ import annotations

import ast
import hashlib
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

# Longest bytecode suffix we keep under the eCryptfs limit. ".cpython-311.pyc"
# is 16 bytes; the free-threaded ".cpython-313t.pyc" tag is 17.
BYTECODE_SUFFIX = ".cpython-313t.pyc"
MAX_BYTECODE_BYTES = 142
MAX_STEM_LENGTH = MAX_BYTECODE_BYTES - len(BYTECODE_SUFFIX)
HASH_HEX_LEN = 8

SKIP_DIR_NAMES = {
    ".git",
    ".hg",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
    ".tox",
    ".venv",
    "__pycache__",
    "build",
    "dist",
    "env",
    "node_modules",
    "venv",
}

if len(BYTECODE_SUFFIX) != 17 or MAX_STEM_LENGTH != 125 or MAX_BYTECODE_BYTES != 142:
    raise RuntimeError("bytecode filename limit constants drifted from the eCryptfs rule")


class ShortenError(Exception):
    """A rename would collide or a rewritten file would no longer parse."""


def shortened_stem(stem: str) -> str:
    """Return a stable stem of at most ``MAX_STEM_LENGTH`` characters.

    The result is ``prefix + "_" + sha256(stem)[:HASH_HEX_LEN]``. ``prefix``
    is the longest readable head of ``stem`` that leaves room for the
    underscore and the hash, with trailing underscores stripped so the join
    does not become ``__``.
    """

    digest = hashlib.sha256(stem.encode("utf-8")).hexdigest()[:HASH_HEX_LEN]
    prefix_budget = MAX_STEM_LENGTH - HASH_HEX_LEN - 1
    prefix = stem[:prefix_budget].rstrip("_")
    if not prefix:
        prefix = "m"
    shortened = prefix + "_" + digest
    if len(shortened) > MAX_STEM_LENGTH:
        raise ShortenError(
            "shortened stem is %s bytes (limit %s)" % (len(shortened), MAX_STEM_LENGTH)
        )
    if not shortened.isidentifier():
        raise ShortenError("shortened stem is not an identifier: %s" % shortened)
    return shortened


def _python_files(root: Path) -> List[Path]:
    files: List[Path] = []
    for dirpath, dirnames, filenames in os.walk(str(root)):
        dirnames[:] = [
            name
            for name in dirnames
            if name not in SKIP_DIR_NAMES and not name.endswith(".egg-info")
        ]
        for filename in filenames:
            if filename.endswith(".py"):
                files.append(Path(dirpath) / filename)
    return files


def _is_under(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
    except ValueError:
        return False
    return True


def _replace_token(text: str, old: str, new: str) -> str:
    """Replace ``old`` only where it is a whole ASCII identifier.

    ``new`` is an identifier, but the match is spliced in directly so ``re``
    never treats backslashes in a replacement string as substitutions.
    """

    pattern = re.compile(r"\b" + re.escape(old) + r"\b", re.ASCII)
    pieces: List[str] = []
    cursor = 0
    for match in pattern.finditer(text):
        pieces.append(text[cursor : match.start()])
        pieces.append(new)
        cursor = match.end()
    pieces.append(text[cursor:])
    return "".join(pieces)


def _replace_stems(text: str, pairs: Sequence[Tuple[str, str]]) -> str:
    # ``pairs`` is longest original stem first. Each new stem is at most
    # MAX_STEM_LENGTH characters and every original stem is longer than that,
    # so a replacement cannot contain another original stem as a token.
    for old, new in pairs:
        text = _replace_token(text, old, new)
    return text


def shorten_module_filenames(root: Path) -> int:
    """Rewrite ``root`` in place. Return 0 on success and 1 on failure.

    Nothing is written or renamed until every renamed path is known to be free
    and every rewritten file still parses.
    """

    try:
        _shorten(root)
    except ShortenError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    return 0


def _shorten(root: Path) -> None:
    # ``resolve`` on an existing directory is valid on Python 3.8. Callers
    # must pass a directory; ``main`` checks that before calling in.
    root = root.resolve()
    src_root = root / "src"
    py_files = _python_files(root)
    candidates = [
        path
        for path in py_files
        if len(path.stem) > MAX_STEM_LENGTH and _is_under(path, src_root)
    ]
    if not candidates:
        return

    stems = sorted({path.stem for path in candidates}, key=lambda stem: (-len(stem), stem))
    mapping: Dict[str, str] = {}
    used: Dict[str, str] = {}
    for stem in stems:
        new_stem = shortened_stem(stem)
        previous = used.get(new_stem)
        if previous is not None:
            raise ShortenError(
                "rename collision: %s and %s both shorten to %s" % (previous, stem, new_stem)
            )
        used[new_stem] = stem
        mapping[stem] = new_stem

    for path in candidates:
        destination = path.with_name(mapping[path.stem] + ".py")
        if destination.exists():
            raise ShortenError("rename collision: %s would overwrite %s" % (path, destination))

    pairs = [(stem, mapping[stem]) for stem in stems]
    rewrites: List[Tuple[Path, str]] = []
    for path in py_files:
        text = path.read_text(encoding="utf-8")
        rewritten = _replace_stems(text, pairs)
        if rewritten == text:
            continue
        try:
            ast.parse(rewritten, filename=str(path))
        except SyntaxError as exc:
            raise ShortenError("rewritten file no longer parses: %s (%s)" % (path, exc))
        rewrites.append((path, rewritten))

    for path, rewritten in rewrites:
        path.write_text(rewritten, encoding="utf-8")

    for path in sorted(candidates, key=lambda item: (-len(item.stem), str(item))):
        destination = path.with_name(mapping[path.stem] + ".py")
        path.rename(destination)
        print("renamed %s -> %s" % (path.relative_to(root), destination.relative_to(root)))


def main(argv: Optional[Sequence[str]] = None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    if len(argv) > 1:
        print("usage: shorten_module_filenames.py [ROOT]", file=sys.stderr)
        return 2
    if argv:
        root = Path(argv[0])
    else:
        # .github/scripts/<this file> -> repository root.
        root = Path(__file__).resolve().parents[2]
    if not root.is_dir():
        print("error: not a directory: %s" % root, file=sys.stderr)
        return 2
    return shorten_module_filenames(root)


if __name__ == "__main__":
    sys.exit(main())
