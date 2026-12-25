"""text_chunker must not put a space inside a number that arrives in several pieces."""

import pytest

from elevenlabs.realtime_tts import text_chunker


@pytest.mark.parametrize(
    "pieces, expected",
    [
        (["Pi is ", "3", ".", "14", " today"], ["Pi is ", "3.14 ", "today "]),
        (["Pi is ", "3", ".14", " today"], ["Pi is ", "3.14 ", "today "]),
        (["Pi is ", "3.", "14", " today"], ["Pi is ", "3.14 ", "today "]),
        (["It costs $", "1", ",", "000", ",", "000"], ["It costs $1,000,000 "]),
        (["Meet at ", "10", ":", "30"], ["Meet at ", "10:30 "]),
        (["Call ", "555", "-", "0134"], ["Call ", "555-0134 "]),
        (["Pi is ", "3", ".", "", "14", " today"], ["Pi is ", "3.14 ", "today "]),
    ],
)
def test_number_split_across_pieces_stays_whole(pieces, expected):
    assert list(text_chunker(iter(pieces))) == expected


@pytest.mark.parametrize(
    "pieces, expected",
    [
        (["It was 2024", ".", "Then"], ["It was 2024. ", "Then "]),
        (["one, 2", ", 3"], ["one, 2, ", " 3 "]),
        (["Hello, how are you?", "I am fine."], ["Hello, how are you? ", "I am fine. "]),
        (["Room 5", "."], ["Room 5. "]),
        (["Room 5", ".", "", " Next"], ["Room 5. ", " Next "]),
    ],
)
def test_punctuation_after_a_number_still_ends_the_block(pieces, expected):
    assert list(text_chunker(iter(pieces))) == expected
