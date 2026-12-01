import pytest

from greet import greet


def test_greet():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_strips_spaces():
    assert greet("  Ada  ") == "Hello, Ada!"


def test_greet_rejects_empty_name():
    with pytest.raises(ValueError):
        greet("   ")
