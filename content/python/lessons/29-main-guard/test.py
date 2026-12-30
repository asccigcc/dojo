from dojo_helper import part  # also puts work/ on the import path

from practice import main


def test_greets_each_name():
    assert main(["prog", "ana", "ben"]) == ["hello ana", "hello ben"]


def test_defaults_to_world():
    assert main(["prog"]) == ["hello world"]
