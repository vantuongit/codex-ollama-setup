# Codex CLI + Ollama cheat sheet

Checked 2026-12-09 · Codex CLI 0.174.0 · Ollama 0.40.21 · qwen3.5:4b · macOS (Apple M2, 16 GB).

## 1. Install
| Tool | Command (official docs) |
|---|---|
| Ollama (macOS) | the app from ollama.com/download |
| Codex CLI | `npm install -g @openai/codex` or `brew install --cask codex` |

Check: `codex --version` · `ollama --version`

## 2. Model and context
```sh
ollama pull qwen3.5:4b
launchctl setenv OLLAMA_CONTEXT_LENGTH 64000   # macOS; then quit and reopen the Ollama app
ollama ps                                       # CONTEXT column should say 64000 while the model is loaded
```
Ollama's Codex page: "Use a context window of at least 64k tokens for Codex." Below 24 GiB of VRAM the default is 4,096.

## 3. Start Codex on the local model
```sh
cd your-project
ollama launch codex --model qwen3.5:4b
```
- No ChatGPT sign-in is needed for the local model.
- If Codex asks "Trust this folder?", read it and answer for your project.
- It writes `~/.codex/ollama-launch.config.toml` and `~/.codex/model.json`, and updates `~/.ollama/config.json` (with a backup). Your main `~/.codex/config.toml` was not changed here.
- `--model` worked here but isn't on Ollama's docs page (the docs pick the model with `/model` inside Codex).

Without `ollama launch` (tested as a one-shot, clean Codex home):
```sh
codex exec --oss --local-provider ollama -m qwen3.5:4b "Reply with the single word OK."
```
Codex warns that it has no metadata for the model and uses fallback defaults. With the normal `~/.codex` this run hung on the 16 GB Mac. The catalog that `ollama launch` writes supplies the metadata.

## 4. The 46K-token trap and the fix
On this Mac, the **ChatGPT desktop app** had enabled 11 plugins and an MCP server in `~/.codex/config.toml` (`[plugins...]` and `[mcp_servers...]` sections), and Codex CLI loaded them for the local model too.
The first request of the task was **45,970 tokens** and Ollama needed **8 min 16 s** just to read it. With a clean Codex home, the same task started at **6,663 tokens** (a one-word test question: 4,338).
If local requests are slow, check that file.

Fix: a clean Codex home folder with only Ollama's profile.
```sh
ollama launch codex --model qwen3.5:4b        # once, so the profile and model.json exist (quit with /quit while idle)
mkdir ~/.codex-local                           # a new, empty folder
cp ~/.codex/ollama-launch.config.toml ~/.codex-local/
echo 'model_reasoning_effort = "medium"' > ~/.codex-local/config.toml   # what the video used (take 4)
CODEX_HOME=~/.codex-local codex --profile ollama-launch
```
`ollama launch codex` itself ignores `CODEX_HOME`, so start Codex directly with the profile. The profile points at `~/.codex/model.json`, so keep that file (don't run `--restore` while you use the clean home).

## 5. Stop and undo
- Stop a running task: `Esc` inside Codex first. In 0.174.0, `/quit` during a task printed "Any running work continues" (`codex agents` lists it).
- Remove the Ollama profile and catalog: `ollama launch codex --restore`
- Optional: delete the clean home, only if you made it just for this: `rm -rf ~/.codex-local`
