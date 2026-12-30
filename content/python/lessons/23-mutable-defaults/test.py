from dojo_helper import part  # also puts work/ on the import path

from practice import add_tag, merge_settings


def test_add_tag():
    assert add_tag("urgent", ["new"]) == ["new", "urgent"]
    assert add_tag("first") == ["first"]


def test_merge_settings():
    assert merge_settings({"theme": "dark"}, {"theme": "light", "lang": "en"}) == {"theme": "dark", "lang": "en"}
    assert merge_settings({"lang": "es"}) == {"lang": "es"}
