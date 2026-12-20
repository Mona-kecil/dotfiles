## Tools

Use `fff` for file search/grep when exposed; otherwise `rg` and `fd`.
Prefer `strobe` (benchmarks/profiling), `tear` (property/model tests), `ast-grep` (not `sg`), `sd`, `difft`, `watchexec`, `jq`, `yq`, `gh`, and `uv`/`ruff`/`ty` (Python) when installed.

## API keys and tokens

Deadbolt (`deadbolt`) holds every API key and token. It syncs between the Omarchy machine and the MacBook, so a key stored on one reaches the other. Do not keep keys in worktree files, shell profiles, notes or chat. Worktrees get deleted, and a key kept there is lost.

- Look first: `deadbolt ls`. Name items `<service>-<project>-<purpose>`, such as `cloudflare-fud-ci`.
- Pass a key by reference, never by value: `deadbolt run --env CLOUDFLARE_API_TOKEN=deadbolt://cloudflare-fud-ci/credential -- <command>`. For a local env file, write a template of `KEY=deadbolt://…` lines and use `deadbolt run --env-file <template>` or `deadbolt inject`.
- Store a new key the moment the user gives it. In T3 Code, ask with `request_secret` and `delivery: "file"`, then run `deadbolt new api credential=- --name <item> < "$file"`. Store it before you use it anywhere else.
- To copy a key into a service such as a GitHub secret, read it inside `deadbolt run` so the value never prints. Record each place that holds a copy in the item's notes.
- If the store is locked (exit code 3), ask the user to run `deadbolt unlock`. Never ask for the passphrase.

## pstack model overrides

feature, refactoring: sonnet @high
bug-fix: sonnet @high
perf-issue: neon @high
hillclimb: neon @high
judgment and prose: opus @high
strongest judgment: gpt-6-astra @high, opus @high
arena runners: sol @high, opus @xhigh
arena cross-judge pool: sol @high, opus @xhigh
swarm workers: sonnet @high
interrogate reviewers: sol @high, opus @xhigh
thermos reviewers: opus @high
no-comments reviewer: sonnet @high

default effort: session
