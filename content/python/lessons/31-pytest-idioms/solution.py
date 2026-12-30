import pytest


def slugify(text):
    return "-".join(text.lower().split())


@pytest.fixture
def samples():
    return {"Hello World": "hello-world", "  a   b ": "a-b"}


@pytest.mark.parametrize(
    ("text", "expected"),
    [("Hello World", "hello-world"), ("  a   b ", "a-b"), ("One", "one"), ("", "")],
)
def test_slugify(text, expected):
    assert slugify(text) == expected


def test_samples_are_slugified(samples):
    assert all(slugify(text) == slug for text, slug in samples.items())
