## UI and implementation decisions

Apply these rules to every layout. Cut taglines, redundant helper text, and secondary labels. If a screen needs explanatory copy or a separator to make sense, fix the layout. Retain permission disclosures, actionable errors, and accessible labels.

## Tools

For any file search or grep in the current git-indexed directory, use fff tools when the session exposes them. Otherwise use `rg` and `fd`.

Installed CLIs differ by host, so run `command -v` before using one, and fall back to what is there: `rg`, `fd`, `bat`, `jq`, `yq` (mikefarah), `ast-grep` for structural search and rewrites (call `ast-grep`, not `sg`), `sd` for find-and-replace, `difft` for syntax-aware diffs, `watchexec` to rerun commands on file changes, `hyperfine` for benchmarks, `gh`, and `uv`, `ruff`, `ty` for Python.

## API keys and tokens

Deadbolt (`deadbolt`) holds every API key and token. It syncs between the Omarchy machine and the MacBook, so a key stored on one reaches the other. Do not keep keys in worktree files, shell profiles, notes or chat. Worktrees get deleted, and a key kept there is lost.

- Look first: `deadbolt ls`. Name items `<service>-<project>-<purpose>`, such as `cloudflare-fud-ci`.
- Pass a key by reference, never by value: `deadbolt run --env CLOUDFLARE_API_TOKEN=deadbolt://cloudflare-fud-ci/credential -- <command>`. For a local env file, write a template of `KEY=deadbolt://…` lines and use `deadbolt run --env-file <template>` or `deadbolt inject`.
- Store a new key the moment the user gives it. In T3 Code, ask with `request_secret` and `delivery: "file"`, then run `deadbolt new api credential=- --name <item> < "$file"`. Store it before you use it anywhere else.
- To copy a key into a service such as a GitHub secret, read it inside `deadbolt run` so the value never prints. Record each place that holds a copy in the item's notes.
- If the store is locked (exit code 3), ask the user to run `deadbolt unlock`. Never ask for the passphrase.

## Calling the other agent

In a T3 Code session, Claude and Codex call each other through T3's `delegate_task` tool, which may carry an `mcp__t3-code__` prefix. Native subagents can't cross that line: Claude's `Agent` tool rejects `gpt-*` models, and Codex can't run Claude models.

Call `orchestrator_capabilities` first and use only what its catalog lists. Then set `target` from this table:

| Row entry | `providerInstanceId` | `model` | `options` |
| --- | --- | --- | --- |
| `sol @high` | `codex` | the newest `gpt-*-sol` in the catalog | `{ "reasoningEffort": "high" }` |
| `opus @high` | `claudeAgent` | `claude-opus-5-5` | `{ "effort": "high" }` |
| `neon @high` | `antigravity` | `gemini-4-neon` | `{ "thought_level": "high" }` |

Other `gpt-*` and Claude models follow the same shape. Each provider names its effort option differently, and the full Claude ID only works here; pstack rows and Claude's `Agent` tool use `opus`.

The child sees only your `task` text, so include the goal, context, paths, and the evidence you want back.

Panel rows run one agent per entry. On any other row, take the first entry you can run natively. Delegate only when none qualifies or the user names a model.

Outside T3 Code these tools don't exist. If a model can't be reached, say so instead of switching models.

## pstack model overrides

feature, refactoring: sonnet @high
bug-fix: sonnet @high
perf-issue: neon @high
hillclimb: neon @high
judgment and prose: opus @high
strongest judgment: gpt-6-astra @high, opus @high
how explorer: sonnet @high
how explainer: opus @high
why investigators: sonnet @high
why synthesizer: opus @high
reflect tooling: sonnet @high
reflect judgment, divergent, synthesizer: opus @high
arena runners: sol @high, opus @xhigh
arena cross-judge pool: sol @high, opus @xhigh
swarm workers: sonnet @high
architect runners: sol @high, opus @xhigh
interrogate reviewers: sol @high, opus @xhigh
thermos reviewers: opus @high
no-comments reviewer: sonnet @high

default effort: session
