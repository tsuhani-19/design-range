#!/usr/bin/env python3
"""UserPromptSubmit hook for the DesignRange plugin.

Agents decide whether to load a skill from its description, and often skip it on
a short prompt such as "build a landing page". This hook closes that gap: when
the prompt looks like user-interface work, it adds one short reminder to the
context so the agent loads the design-range skill first.

It only adds context. It never blocks, edits or runs anything else.

Opt out:  export DESIGN_RANGE_HOOK=off
Input:    the hook JSON on stdin (uses the "prompt" field).
Output:   a JSON object with additionalContext, or nothing.
If the project already has a DESIGN.md, the reminder tells the agent to extend it.
Always exits 0, so a bug here can never stop a prompt from going through.
"""
import json
import os
import re
import sys

UI_WORDS = re.compile(
    r"\b("
    r"landing\s*page|home\s*page|homepage|web\s*page|webpage|web\s*site|website|"
    r"pricing\s*page|dashboard|admin\s*panel|web\s*app|"
    r"ui|ux|user\s+interface|front[\s-]?end|"
    r"mock\s*-?up|wireframe|hero\s+section|navbar|navigation\s+bar|sidebar|"
    r"login\s+(page|screen|form)|sign[\s-]?up\s+(page|screen|form)|"
    r"design\s+system|style\s+guide|"
    r"restyle|redesign|re-design|make\s+it\s+(look|prettier|bolder|calmer)|"
    r"single\s+html\s+file|html\s+page|"
    r"react\s+component|vue\s+component|svelte\s+component|tailwind|(style|styling|restyle)\s+(the\s+)?(css|page|site)"
    r")\b",
    re.IGNORECASE,
)

REMINDER = (
    "This request involves building, restyling or reviewing a user interface. "
    "Before writing any code, load the design-range skill, then write its short "
    "Design Brief in your reply: two finalist directions with the pick and why, "
    "plus a Boldness setting (quiet, balanced or bold). If the request is not "
    "actually about visual design, ignore this note."
)


EXTEND_REMINDER = (
    "This request involves building, restyling or reviewing a user interface, and this "
    "project already has a DESIGN.md. Load the design-range skill, read DESIGN.md first and "
    "treat it as the direction: do not pick a new style. Write a short page-level brief, "
    "build with the existing tokens, then update DESIGN.md. If the request is not actually "
    "about visual design, ignore this note."
)


def has_design_file(data) -> bool:
    cwd = data.get("cwd") if isinstance(data, dict) else None
    if not isinstance(cwd, str) or not cwd:
        cwd = os.getcwd()
    try:
        return os.path.isfile(os.path.join(cwd, "DESIGN.md"))
    except OSError:
        return False


def main() -> int:
    if os.environ.get("DESIGN_RANGE_HOOK", "").lower() in ("off", "0", "false"):
        return 0
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    prompt = data.get("prompt") if isinstance(data, dict) else None
    if not isinstance(prompt, str):
        return 0
    text = prompt.strip()
    # Slash commands (including /design-range itself) and already-mentioned skill: stay quiet.
    if text.startswith("/") or "design-range" in text.lower():
        return 0
    if not UI_WORDS.search(text):
        return 0
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": EXTEND_REMINDER if has_design_file(data) else REMINDER,
        }
    }))
    return 0


if __name__ == "__main__":
    sys.exit(main())
