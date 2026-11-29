---
name: safeguard
description: Prevent a recurring engineering error using evidence and a proportionate, verifiable safeguard. Use when asked to stop a mistake from happening again.
license: MIT
disable-model-invocation: true
---

# Safeguard

Identify the concrete mistake and its evidence from the user's examples, accessible history, tests, or review records. If recurrence is not established, say so and use the confirmed example rather than inventing others. Trace the cause and choose the smallest effective protection: simplify the design, strengthen types or boundary validation, add a lint or CI check, or add a behavioral regression test. Use instructions for judgment that cannot reasonably be enforced mechanically.

Work within the authorized scope. Demonstrate that the safeguard catches the known error when practical, and that the valid case still passes. Report the evidence, protection, verification, and remaining limitations.
