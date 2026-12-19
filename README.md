<!-- BEGIN_DOCS -->
<div align="center">

<a name="readme-top"></a>

<img alt="gif-header" src="https://github.com/lpsm-dev/lpsm-dev/blob/main/.github/assets/gif-header.gif" width="225"/>

<h2>Tech Challenges</h2>

[![Semantic Release](https://img.shields.io/badge/%20%20%F0%9F%93%A6%F0%9F%9A%80-semantic--release-e10079.svg)]()
[![Commitizen friendly](https://img.shields.io/badge/commitizen-friendly-brightgreen.svg)]()

---

<img alt="gif-about" src="https://github.com/lpsm-dev/lpsm-dev/blob/main/.github/assets/gif-about.gif" width="225"/>

<p>The idea is to bring together things I've learned and done along my IT journey</p>

<p>
  <a href="#-getting-started-">Getting Started</a>&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;
  <a href="#hubs">Hubs</a>&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;
  <a href="#-versioning-">Versioning</a>&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;
  <a href="#-troubleshooting-">Troubleshooting</a>
</p>

</div>

---

## ➤ Getting Started <a name="#-getting-started"></a>

### Setup

For local checks, install Task, Lefthook, Gitleaks, actionlint and Python 3. Run `task hooks` once per clone. Before each commit, `task staged` checks staged changes for whitespace errors and secrets. Before each push, `task check` runs the pull request checks.

Install Python 3, yamllint and the standalone Commitizen CLI (`uv tool install commitizen==4.2.1`). When migrating, back up any custom Git hooks and retire the legacy `commit-msg` hook before running `task hooks`. Lefthook checks staged JSON and YAML files, validates the commit message and checks commits ahead of `origin/main` before push. Keep that reference current with `git fetch origin main`.

To configure your system for the development of this project, follow the steps below:

- Clone the git repository to your local environment.
- Install [asdf](https://asdf-vm.com/) to manage runtime dependencies.
- Install runtime dependencies.

```bash
cut -d' ' -f1 .tool-versions | xargs -I{} sh -c 'asdf plugin add "$1"' -- {} && asdf install
```

- Follow the instructions after installing the tools in `.tool-versions` with `asdf`.
- Run task from the root of the repository to see available commands. We use task in place of make for this project. See [Taskfile.yaml](Taskfile.yaml) for more information.

### Direnv

Set the sensitive information in a .env file and run this command:

```bash
export $(grep -v '^#' .env | xargs)
```

### Nix Shell

In this project, we are implementing Nix Shell to facilitate setting up a new environment with all the tools we are likely to use.

To do this, we configure the 'shell.nix' file, where we specify the tools we need one by one.

To generate this temporary environment, run the following command:

```bash
nix-shell
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## ➤ Hubs <a name="#-hubs"></a>

- [AI](./hubs/10-ai/)
- [Blockchain](./hubs/20-blockchain/)
- [Cloud](./hubs/30-cloud/)
- [Database](./hubs/40-database/)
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
