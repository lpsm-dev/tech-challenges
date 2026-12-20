<!-- BEGIN_DOCS -->
<div align="center">

<a name="readme-top"></a>

<img alt="gif-header" src="https://github.com/lpsm-dev/lpsm-dev/blob/main/.github/assets/gif-header.gif" width="225"/>

<h2>Tech Challenges</h2>

Explore engineering exercises by topic. Start with a small Python lab, then inspect the data and operational assumptions behind each example.

[Getting started](#getting-started) · [Hubs](#hubs) · [Contributing](CONTRIBUTING.md)

</div>

---

## Getting started

### Setup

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

### Git hooks

For local checks, install Task, Lefthook, Gitleaks, actionlint and Python 3. Run `task hooks` once per clone. Before each commit, `task staged` checks staged changes for whitespace errors and secrets. Before each push, `task check` runs the pull request checks.

Install Python 3, yamllint and the standalone Commitizen CLI (`uv tool install commitizen==4.2.1`). When migrating, back up any custom Git hooks and retire the legacy `commit-msg` hook before running `task hooks`. Lefthook checks staged JSON and YAML files, validates the commit message and checks commits ahead of `origin/main` before push. Keep that reference current with `git fetch origin main`.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Hubs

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

### Historical COVID-era projects

These offline labs use synthetic examples. Each retains its source license and documents the historical integration boundary. Run `task check` to verify the examples together.

- [CSV snapshots and replica consistency](hubs/60-kubernetes/corona-tracker/)
- [Stream replay and duplicate counts](hubs/80-observability/kafka-elastic-streaming/)
- [Text cleanup and sentiment labels](hubs/10-ai/sentiment-analysis/)

## ➤ Versioning <a name="#-versioning"></a>

Use `git log --oneline` to inspect the change history.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## ➤ Troubleshooting <a name="#-troubleshooting"></a>

If you have any problems, [open an issue in this project](https://github.com/lpsm-dev/tech-challenges/issues).

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## ➤ Show your support <a name="-show-your-support"></a>

<div align="center">

Give me a ⭐️ if this project helped you!

<img alt="gif-footer" src="https://github.com/lpsm-dev/lpsm-dev/blob/main/.github/assets/yoda.gif" width="225"/>

Made with 💜 by [me](https://github.com/lpsm-dev) 👋 inspired on [readme-md-generator](https://github.com/kefranabg/readme-md-generator)
