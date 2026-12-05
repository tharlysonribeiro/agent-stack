# Agent Stack

A personal plugin for Claude Code and Codex, with engineering guidelines and a session hook.

Use [`coding-guidelines`](skills/coding-guidelines/SKILL.md) for everyday engineering. [`karpathy-guidelines`](skills/karpathy-guidelines/SKILL.md) is available on explicit request. The `SessionStart` hook adds a short set of coding defaults to new sessions and requires Python 3.

## Why these skills exist

Coding agents need clear expectations, context from the codebase, and checks that show a change works. Agent Stack brings these practices together as small skills you can invoke when a task calls for them.

The SessionStart hook supplies concise coding defaults. For deeper guidance, choose a skill explicitly. In Codex, invoke it with `$skill-name`; in Claude Code, use `/agent-stack:skill-name`.

### Make focused changes

Use [coding-guidelines](skills/coding-guidelines/SKILL.md) to choose a simple design, keep changes scoped, and verify behavior. Its Easier To Change (ETC) principle favors designs where likely changes stay local without adding flexibility for imagined futures. Use [karpathy-guidelines](skills/karpathy-guidelines/SKILL.md) when you want to apply the original Karpathy Guidelines.

```text
$coding-guidelines implement the order filter and verify it
$karpathy-guidelines review this refactor
```

### Review code quality

Use [code-quality](skills/code-quality/SKILL.md) for a deep review of structural complexity, abstractions, and maintainability.

```text
$code-quality review these changes for structural problems and meaningful simplifications
```

### Understand before changing

Use [decode](skills/decode/SKILL.md) to explore how a subsystem works and, when relevant, investigate the record behind its design. Use [blast-radius](skills/blast-radius/SKILL.md) to check what a proposed change could affect beyond the diff.

```text
$decode how does authentication work and why was it designed this way?
$blast-radius what could this API change break?
```

### Prevent recurring mistakes

Use [safeguard](skills/safeguard/SKILL.md) to investigate a recurring error and add a proportionate protection, such as a test or a configuration check.

```text
$safeguard prevent skills from being omitted from the plugin manifest
```

### Write clearly

Use [unslop](skills/unslop/SKILL.md) to remove generic AI-sounding language while preserving the author's meaning, language, and voice.

```text
$unslop make this PR description clear and natural
```

## Reference

All skills are explicitly invoked.

- **[coding-guidelines](skills/coding-guidelines/SKILL.md)**: Practical guidance for design, focused changes, tests, verification, and ETC (Easier To Change).
- **[code-quality](skills/code-quality/SKILL.md)**: Deep review of structural complexity and maintainability.
- **[karpathy-guidelines](skills/karpathy-guidelines/SKILL.md)**: The original behavioral guidelines for reducing coding mistakes.
- **[decode](skills/decode/SKILL.md)**: Explain how code works and investigate the reasons behind its design.
- **[blast-radius](skills/blast-radius/SKILL.md)**: Investigate downstream risks and verify the assumptions behind a change.
- **[safeguard](skills/safeguard/SKILL.md)**: Prevent a recurring error with a verifiable protection.
- **[unslop](skills/unslop/SKILL.md)**: Revise writing while preserving meaning and voice.

## Install the plugin

### Claude Code

```text
/plugin marketplace add tharlysonribeiro/agent-stack
/plugin install agent-stack@agent-stack
```

### Codex

```bash
codex plugin marketplace add tharlysonribeiro/agent-stack
codex plugin add agent-stack@agent-stack
```

Alternatively, install **Agent Stack** from Codex's Plugins directory after adding the marketplace. Review and trust the `SessionStart` hook when prompted.

For local development, use the repository path instead of `tharlysonribeiro/agent-stack`.

## Install skills with APM

The APM package includes the skills. The session hook is provided by the plugin.

```bash
apm install tharlysonribeiro/agent-stack#master --target agent-skills
```

This installs the latest version from the `master` branch.

MCP setup lives in [Agent MCP](https://github.com/tharlysonribeiro/agent-mcp).

## Project instructions

`AGENTS.md` contains shared guidance for work inside this repository. `CLAUDE.md` imports it for Claude Code. Installing the plugin does not copy either file into consuming projects.

See [DEVELOPING.md](DEVELOPING.md) for project organization and local validation commands.

## Acknowledgements

The skills and guidelines draw inspiration from Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack). Thank you to Lauren for sharing this work:

- `decode` draws on [how](https://github.com/cursor/plugins/blob/main/pstack/skills/how/SKILL.md), [why](https://github.com/cursor/plugins/blob/main/pstack/skills/why/SKILL.md), and [teach](https://github.com/cursor/plugins/blob/main/pstack/skills/teach/SKILL.md).
- `blast-radius` draws on [blast-radius](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md).
- `safeguard` draws on [correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md).
- `unslop` draws on [unslop](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md).
- `coding-guidelines` draws on [attack-the-premise](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-attack-the-premise/SKILL.md).
- `code-quality` is inspired by [thermo-nuclear-code-quality-review](https://github.com/cursor/plugins/blob/main/cursor-team-kit/skills/thermo-nuclear-code-quality-review/SKILL.md) from the Cursor Team Kit.


The bundled Karpathy Guidelines use [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) as a reference. The skill retains the source attribution and MIT license declaration.
