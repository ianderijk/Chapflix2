import pytest
from pathlib import Path

from infra.content.content_load import _strip_path, walk_content, Content, ContentType, _is_loaded


def test_strip_path(media_files):
    path = media_files.get() / "Show" / "S1E3.mp4"
    actual = _strip_path(path)
    expected = Path("Show/S1E3.mp4")
    assert actual == expected


def test_walk_content(media_files, create_test_files):
    expected = [
        Content(ContentType.FILM, media_files.get() / "Film" / "Film.mp4", False),
        Content(ContentType.SHOW, media_files.get() / "Show" / "S1E1.mp4", False),
        Content(ContentType.SHOW, media_files.get() / "Show" / "S1E2.mp4", False),
    ]
    actual = walk_content()

    assert all(x in expected for x in actual)
    assert all(x in actual for x in expected)


def test_is_loaded(get_loaded_content):
    # import pdb
    # pdb.set_trace()


    stripped_path_success = Path("TheSimpsons/S2E1.mp4")
    stripped_path_fail = Path("Does/Not/Exist")

    assert _is_loaded(stripped_path_success)
    assert not _is_loaded(stripped_path_fail)
