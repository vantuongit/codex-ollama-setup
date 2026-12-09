# Codex CLI + Ollama setup: run Codex free and local (Shipped Tonight)

Companion repo for the video **[Codex CLI + Ollama: Run Codex Free and Local](https://youtu.be/mm9uVn15HiY)** (public from Dec 13, 2026, 00:00 GMT+7).

Recorded and tested on **2026-12-09** with Codex CLI 0.174.0, Ollama 0.40.21 and qwen3.5:4b on an Apple M2 Mac with 16 GB of memory (macOS).

- [`CHEATSHEET.md`](CHEATSHEET.md): setup and troubleshooting commands, the 46K-token trap and the clean-home fix, how to stop and undo.
- [`ollama-launch.config.toml`](ollama-launch.config.toml): the Codex profile that `ollama launch codex` wrote on this Mac.
- [`demo/`](demo/): the expense tracker used in the video, before the task (5 tests).
- [`results/`](results/): the code the local model wrote in 25 minutes, as unedited `git diff` patches.

## Quick start (macOS)

```sh
ollama pull qwen3.5:4b
launchctl setenv OLLAMA_CONTEXT_LENGTH 64000   # then quit and reopen the Ollama app
cd your-project
ollama launch codex --model qwen3.5:4b
```

**If your `~/.codex/config.toml` has plugins** (on this Mac the ChatGPT desktop app had enabled 11 plugins and an MCP server), Codex CLI loads them for the local model too. Here that made the first request 45,970 tokens (Ollama needed 8 min 16 s just to read it). Use a clean Codex home:

```sh
mkdir ~/.codex-local
cp ~/.codex/ollama-launch.config.toml ~/.codex-local/
echo 'model_reasoning_effort = "medium"' > ~/.codex-local/config.toml
CODEX_HOME=~/.codex-local codex --profile ollama-launch
```

## What happened in the video (same task, same Mac, 25-minute cap)

Task: *Add a --month YYYY-MM option to spend.py that only counts expenses from that month. Add a test for it, update the README, and run python3 -m unittest.*

| Run | First request | Result after 25 min |
|---|---|---|
| qwen3.5:4b, normal `~/.codex` | 45,970 tokens, first word at 8 min 25 s | `--month 2026-10` total correct, 10 failures + 1 error, README unchanged ([patch](results/take3-default-home.patch)) |
| qwen3.5:4b, clean `CODEX_HOME` | 6,663 tokens, reading files in under 1 min | October, September and all-months totals correct, 10 tests / 1 failure, README updated ([patch](results/take4-clean-home.patch)) |
| Codex default model (GPT-6.2-Sol, ChatGPT sign-in) | n/a | finished in 38 s, its 7 tests pass |

Try the demo (Python 3, standard library only):

```sh
cd demo
python3 spend.py expenses.csv
python3 -m unittest
cd .. && git apply --directory=demo results/take4-clean-home.patch   # optional: see the local model's version
```

## Who wrote what

- `demo/` (spend.py, tests, README, AGENTS.md) was written by Codex CLI before recording.
- The patches in `results/` were written on camera by **qwen3.5:4b running locally in Codex CLI**.
- Claude only orchestrated, reviewed and tested. MIT licensed.
