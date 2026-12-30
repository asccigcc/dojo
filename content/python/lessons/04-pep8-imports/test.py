from dojo_helper import part  # also puts work/ on the import path

from practice import slug, word_counts


def test_word_counts():
    assert word_counts("call sms call") == {"call": 2, "sms": 1}


def test_slug():
    assert slug("  Hello, World! ") == "hello-world"
