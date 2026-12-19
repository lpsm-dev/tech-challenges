# Event replay and duplicate detection

The original pipeline sent Twitter events through Kafka to an Elasticsearch index visualized in Kibana. This exercise replaces the producer with synthetic events and the index with a Python dictionary. It preserves the preference for extended text, drops author metadata and adds a replay check.

Run inside this directory with Python 3.

```sh
python3 replay.py
python3 -m doctest replay.py
```

| Input | Received | Indexed | Duplicates |
| --- | ---: | ---: | ---: |
| Original batch | 3 | 2 | 1 |
| Same batch twice in one run | 6 | 2 | 4 |

## Experiment

Pass `EVENTS + EVENTS` to `replay`. Use the combined length for the received counter. Why can input volume double while the document count stays flat? Now change the last message while reusing its key. The consumer rejects a conflict instead of silently overwriting the earlier text.

The dictionary lasts one run. For an actual broker, decide how a consumer recovering after a write but before an offset commit would reuse the document key. Track duplicates separately from conflicts. This simulation cannot measure broker lag or prove delivery guarantees.

Adapted from `twitter-realtime-processing-covid` at `867ddf5`, file `src/processing/tweet.py`. See [LICENSE](LICENSE).
