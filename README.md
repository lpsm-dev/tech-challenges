<!-- BEGIN_DOCS -->
<a name="readme-top"></a>

# Tech Challenges

Explore engineering exercises by topic. Start with a small Python lab, then inspect the data and operational assumptions behind each example.

<!-- START_TABLE_OF_CONTENTS -->

1\. [Tech Challenges](#tech-challenges)<br>
&nbsp;&nbsp;&nbsp;1\.1. [1. Getting started](#1-getting-started)<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1\.1.1. [1.1. Git hooks](#11-git-hooks)<br>
&nbsp;&nbsp;&nbsp;1\.2. [2. Hubs](#2-hubs)<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1\.2.1. [2.1. Historical COVID-era projects](#21-historical-covid-era-projects)<br>
&nbsp;&nbsp;&nbsp;1\.3. [3. Documents](#3-documents)<br>

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- END_TABLE_OF_CONTENTS -->

## 1. Getting started

To configure your system for the development of this project, follow the steps below:

- Install Git and Python 3.
- Run the sentiment lab from the repository root with only the Python standard library.

```sh
git clone https://github.com/lpsm-dev/tech-challenges.git
cd tech-challenges
python3 -I -B -m doctest -v hubs/10-ai/sentiment-analysis/sentiment.py
```

Look for `Test passed.` at the end. The examples remove mentions and links, classify polarity and reject invalid scores. They use synthetic text without a network request or API key.

For the full set of checks, install Task and actionlint, then run `task check`. See [CONTRIBUTING.md](CONTRIBUTING.md) for the scope of that command.

### 1.1. Git hooks

For local checks, install Task, Lefthook, Gitleaks, actionlint and Python 3. Run `task hooks` once per clone. Before each commit, `task staged` checks staged changes for whitespace errors and secrets. Before each push, `task check` runs the pull request checks.

Install Python 3 and yamllint. When migrating, back up any custom Git hooks and retire the legacy `commit-msg` hook before running `task hooks`. Lefthook checks staged JSON and YAML files, validates the commit message and checks commits ahead of `origin/main` before push. Keep that reference current with `git fetch origin main`.

## 2. Hubs

- [AI](./hubs/10-ai/)
- [Blockchain](./hubs/20-blockchain/)
- [Cloud](./hubs/30-cloud/)
- [Database](./hubs/40-database/)
- [DevOps](./hubs/50-devops/)
- [Kubernetes](./hubs/60-kubernetes/)
- [Monitoring](./hubs/70-monitoring/)
- [Observability](./hubs/80-observability/)
- [Programming](./hubs/90-programming/)
- [Security](./hubs/100-security/)

### 2.1. Historical COVID-era projects

These offline labs use synthetic examples. Each retains its source license and documents the historical integration boundary. Run `task check` to verify the examples together.

- [CSV snapshots and replica consistency](hubs/60-kubernetes/corona-tracker/)
- [Stream replay and duplicate counts](hubs/80-observability/kafka-elastic-streaming/)
- [Text cleanup and sentiment labels](hubs/10-ai/sentiment-analysis/)

## 3. Documents

Use `git log --oneline` to inspect the change history. If you have any problems, [open an issue in this project](https://github.com/lpsm-dev/tech-challenges/issues).

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- END_DOCS -->
