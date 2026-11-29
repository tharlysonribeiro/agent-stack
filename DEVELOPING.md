# Development guidelines

## Project organization

- `skills/<name>/SKILL.md` contains each skill's instructions.
- `skills/<name>/agents/openai.yaml` contains Codex-specific presentation and invocation settings where needed.
- `.claude-plugin/plugin.json` lists the skills exposed by Claude Code; the Codex plugin discovers the skills directory.
- `hooks/` and the host manifests contain plugin behavior and metadata.

When adding, removing or renaming a skill, update the Claude manifest, README and any affected references. Keep shared guidance in `AGENTS.md` and Claude-specific guidance in `CLAUDE.md`.

## Validate changes

Run from the repository root:

```sh
python3 -m json.tool .claude-plugin/plugin.json >/dev/null
python3 -m json.tool .claude-plugin/marketplace.json >/dev/null
python3 -m json.tool .codex-plugin/plugin.json >/dev/null
python3 -m json.tool .agents/plugins/marketplace.json >/dev/null
python3 hooks/session_start.py </dev/null | python3 -m json.tool >/dev/null
```

There is no automated test suite currently. For skill changes, also check the README entries and host-specific metadata.

## Commit messages

Use Conventional Commit prefixes such as `feat`, `fix`, `docs`, `refactor`, `test` and `chore`. Commits do not publish or release this repository.
