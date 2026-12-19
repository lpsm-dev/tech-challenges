# Snapshot lookup for a replicated worker

The historical tracker looked up a state in a CSV feed and sent results through a bot. The original project also included a Helm chart. Here each simulated worker reads one synthetic snapshot locally. No API, cluster or messaging credentials are needed.

Run inside this directory with Python 3.

```sh
python3 snapshot.py
python3 -m doctest snapshot.py
```

| Synthetic key | Expected response | Interpretation |
| --- | --- | --- |
| AA | 4 | A row is present |
| BB | 0 | The source explicitly reported zero |
| CC | missing | The source supplied no row |

## Experiment

Imagine a rolling update where old and new Pods read different snapshot versions. Change the AA value and compare the two runs. Now append a second AA row. The lookup rejects the ambiguity. Why would returning the first match make a broken rollout harder to diagnose?

For a Kubernetes deployment, sketch a versioned, read-only ConfigMap mounted into a worker. Decide how to verify the snapshot revision on each replica before enabling traffic. Keep delivery separate from lookup. A replica restart that repeats a lookup should never send a second notification.

Adapted from the CSV selection in `corona-tracker` at `5361811`, file `code/actions/github.py`. See [LICENSE](LICENSE).
