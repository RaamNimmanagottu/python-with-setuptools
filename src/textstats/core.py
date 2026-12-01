"""Core logic - plain functions that are easy to test."""

import re
from collections import Counter
from importlib import resources

WORD_RE = re.compile(r"[A-Za-z']+")


def load_stopwords():
    """Read the stopword list that ships inside the package (package data)."""
    text = resources.files("textstats").joinpath("data/stopwords.txt").read_text(encoding="utf-8")
    return {line.strip().lower() for line in text.splitlines() if line.strip()}


def count_text(text):
    """Return a dict with line, word and character counts."""
    return {
        "lines": len(text.splitlines()),
        "words": len(WORD_RE.findall(text)),
        "chars": len(text),
    }


def top_words(text, n=5, skip_stopwords=True):
    """Return the n most common words as (word, count) pairs."""
    words = [w.lower() for w in WORD_RE.findall(text)]
    if skip_stopwords:
        stop = load_stopwords()
        words = [w for w in words if w not in stop]
    return Counter(words).most_common(n)
