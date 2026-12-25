# Contributing to Tech Challenges

Start from `main` and create a branch for one exercise. Use the [setup instructions](README.md#1-getting-started) to run an existing lab first.

## Add a reproducible exercise

Choose a topic in [hubs](hubs/) and give the exercise its own folder. Include a README with the problem, assumptions, prerequisites, command and expected output. Use synthetic inputs and document any external services or costs before a reader runs the example. Preserve licenses and credit adapted material.

## Verify the result

Run the exercise from a clean checkout. For example, the stream lab exercises duplicates without a broker.

```sh
python3 -I -B -m doctest -v hubs/80-observability/kafka-elastic-streaming/replay.py
task check
```

The doctest ends with `Test passed.`. The [shared checks](Taskfile.yaml) check whitespace, lint the task workflow, compile tracked Python files and run the sentiment, snapshot and replay doctests. Run the specific tests for your exercise as well.

## Open a pull request

Target `main`. Explain what readers should learn, include sanitized output and list any steps that require a particular platform or service. Keep secrets, real user data and generated environments out of commits.
