"""Replay a synthetic event stream into a keyed in-memory index.

>>> project({"id": "1", "text": "short", "user": {"name": "demo"}})
('1', 'short')
>>> project({"id": "1", "text": "short", "extended_tweet": {"full_text": "longer"}})
('1', 'longer')
>>> project({"id": "", "text": "missing key"})
Traceback (most recent call last):
...
ValueError: expected non-empty key and text
>>> replay(EVENTS)
({'a': 'first report', 'b': 'second report'}, 1)
>>> replay(EVENTS + EVENTS)
({'a': 'first report', 'b': 'second report'}, 4)
>>> replay([{"id": "a", "text": "invalid update"}, EVENTS[0]])
Traceback (most recent call last):
...
ValueError: conflicting payload for replayed key
"""

EVENTS = [
    {"id": "a", "text": "first report"},
    {"id": "b", "text": "second...", "extended_tweet": {"full_text": "second report"}},
    {"id": "a", "text": "first report"},
]


def project(event):
    key = event.get("id")
    extended = event.get("extended_tweet")
    text = extended.get("full_text") if isinstance(extended, dict) else None
    text = text or event.get("text")
    if not all(isinstance(value, str) and value.strip() for value in (key, text)):
        raise ValueError("expected non-empty key and text")
    return key, text


def replay(events):
    index = {}
    duplicates = 0
    for event in events:
        key, text = project(event)
        if key in index:
            if index[key] != text:
                raise ValueError("conflicting payload for replayed key")
            duplicates += 1
        index[key] = text
    return index, duplicates


if __name__ == "__main__":
    documents, duplicates = replay(EVENTS)
    print(f"received={len(EVENTS)} indexed={len(documents)} duplicates={duplicates}")
