---
name: coding-guidelines
description: Apply focused engineering practices when designing, implementing, reviewing, or refactoring code. Use for scope decisions, abstractions, behavior tests, and verification.
license: MIT
disable-model-invocation: true
---

# Coding Guidelines

## Understand the change

- Read the project's instructions, affected code, and callers before editing. Describe the intended observable behavior and identify what would show it works.
- Resolve consequential ambiguity before dependent work. For reversible choices, use the available evidence, state material assumptions, and proceed.

## Keep the design and diff focused

- Prefer the simplest design that meets the current requirement (KISS and YAGNI). Add an abstraction when it clarifies a real boundary or removes meaningful duplication.
- Keep one source of truth for shared rules (DRY). Similar code can remain separate when sharing it would couple unrelated behavior.
- Keep responsibilities cohesive and interfaces narrow (SOLID). Preserve callers' contracts, extend through existing seams where they fit, and use abstractions at boundaries with volatile dependencies.
- Follow local conventions. Preserve unrelated changes and remove only code made unused by this change.

## Easier To Change (ETC)

- Prefer designs that keep likely changes local, understandable, and low-risk. Avoid coupling that makes a small change require broad edits.
- Optimize for plausible change, not imagined future flexibility; keep today's solution simple.

## Verify behavior

- For a bug, reproduce the failure when feasible, identify the cause, and verify the fix through the original path. If successive fixes fail the same check, test their shared assumption before trying another fix.
- For a feature, check the observable outcome through the public interface. For a refactor, compare behavior before and after the change.
- Run checks proportionate to the change. Report what you ran, what happened, and any essential behavior still unverified.
