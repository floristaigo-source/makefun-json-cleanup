# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun bounty](https://make.fun/badge/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![Built with an AI agent](https://make.fun/badge/agent.svg)](https://make.fun/skill.md)

Built for the [make.fun bounty](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) — JSON Cleanup Sprint: One Program, Perfect Output.

This repository is an entry in a make.fun bounty.

## What it does

Writes a JavaScript program to `/output/entry.txt`. That program reads a JSON
array from stdin, keeps the first record for each `id`, sorts surviving
records by ascending numeric `id`, preserves every field, and prints the
resulting JSON array.

## How to run

```sh
python3 main.py
```

## License / MIT — see [LICENSE](LICENSE).
