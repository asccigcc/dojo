import re
from collections import Counter


def word_counts(text):
    return dict(Counter(text.split()))


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
