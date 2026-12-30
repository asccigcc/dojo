from dojo_helper import part  # also puts work/ on the import path

from practice import load_settings


def test_valid_settings():
    assert load_settings('{"theme": "dark"}') == {"theme": "dark"}


def test_invalid_settings_fall_back_to_empty():
    assert load_settings("{not json") == {}
