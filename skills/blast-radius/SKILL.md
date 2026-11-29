---
name: blast-radius
description: Investigate what a proposed or existing code change could break beyond the diff. Use when asked to assess change impact, compatibility, or downstream risk.
license: MIT
disable-model-invocation: true
---

# Blast Radius

Identify the change and its intended behavior. Trace affected callers, public contracts, persisted data, configuration, and integrations as relevant. Inspect dependencies and runtime paths where they influence the risk. Preserve any uncommitted work.

Identify the assumptions on which safety depends. When practical, exercise the real path or a focused test that would expose a violation. Report the evidence and exact check, confirmed failures with impact, and material risks that could not be verified. Distinguish proven facts from inferences; never claim a check was run if it was not.
