#!/usr/bin/env python3
"""Provide coding guidelines as additional context at session start."""

import json
import sys

CONTEXT = (
    "For coding tasks, read the repository instructions and inspect affected code before editing. "
    "Make the smallest change that satisfies the request. "
    "For bugs, reproduce the failure when feasible and check the fix through the same path. "
    "Run relevant checks and report what you observed. "
    "Detailed guidance is available when the user explicitly invokes coding-guidelines."
)


def main() -> int:
    try:
        hook_input = sys.stdin.read()
        if hook_input.strip():
            json.loads(hook_input)

        json.dump(
            {
                "hookSpecificOutput": {
                    "hookEventName": "SessionStart",
                    "additionalContext": CONTEXT,
                }
            },
            sys.stdout,
            ensure_ascii=False,
        )
        sys.stdout.write("\n")
        return 0
    except (OSError, ValueError) as error:
        print(f"Agent Stack SessionStart hook failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
