---
name: code-quality
description: Review code changes for structural complexity, abstraction quality, and maintainability. Use when asked for a deep code-quality review or to find meaningful simplifications.
license: MIT
disable-model-invocation: true
---

# Code Quality

Review the requested changes for maintainability and structural quality. Look beyond whether the code works: identify clear opportunities to preserve behavior while removing unnecessary concepts, branching, coupling, or indirection.

## Review

- Establish the review scope from the user's request and the current diff. Read surrounding code, callers, and relevant tests or design notes to understand the existing boundaries.
- Look for structural regressions, tangled special cases, misplaced responsibilities, weak contracts, duplicate logic, and abstractions that add indirection without clarity.
- Consider whether a simpler model or ownership boundary could remove complexity. Recommend a larger restructure only when the evidence shows a meaningful improvement and the change is proportionate.
- Treat file size and line count as signals to inspect, not fixed quality limits. Avoid cosmetic or speculative suggestions.
- Keep this a review: do not modify code unless the user also asks for fixes.

## Report

Lead with the highest-impact findings. For each one, include the file and relevant lines, explain the concrete maintenance cost or failure mode, and suggest a focused remedy. Separate confirmed problems from optional simplifications. Omit low-value nits; if no meaningful issues are found, say so and summarize the areas reviewed.
