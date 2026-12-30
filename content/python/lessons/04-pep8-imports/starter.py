import sys, os
from collections import Counter
import json


def word_counts(text):
    return dict(Counter(text.split()))


import re


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
