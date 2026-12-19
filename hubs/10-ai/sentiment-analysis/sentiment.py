"""Separate text cleanup from the historical polarity decision.

>>> clean("RT @demo: this helps https://example.org/more")
'this helps'
>>> clean("hello @demo  https://example.org/a")
'hello'
>>> clean("@demo https://example.org/a")
''
>>> [label(score) for score in (-1, -0.01, 0, 0.01, 1)]
[-1, -1, 0, 1, 1]
>>> label(float("nan"))
Traceback (most recent call last):
...
ValueError: expected polarity between -1 and 1
"""

import re


def clean(text):
    """Remove the original retweet prefix, handles and URLs."""
    text = re.sub(r"^RT\s+@\w+:\s*", "", text)
    text = re.sub(r"https?://\S+|(?<!\w)@\w+", "", text)
    return " ".join(text.split())


def label(score):
    """Map a supplied model score to negative, neutral or positive."""
    if not -1 <= score <= 1:
        raise ValueError("expected polarity between -1 and 1")
    return (score > 0) - (score < 0)


if __name__ == "__main__":
    examples = [
        ("RT @demo: this helps https://example.org/more", 0.8),
        ("The report arrived", 0.0),
        ("Another delay", -0.5),
    ]
    for message, polarity in examples:
        print(label(polarity), clean(message))
