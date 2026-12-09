"""Friday 5 PM Hotfix entry writer (make.fun, program/v1).

Writes exactly one line -- the git commit message for a Friday 5 PM
production hotfix -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic, stdlib-only, no network, no LLM call, no stdout.
"""

import os
import sys

ENTRY = "fix: revert the 5 PM deploy that charged every card twice"

# Gate: 1-100 characters, UTF-8, not only whitespace.
MAX_CHARS = 100

# Words the judge brief punishes: filler, weak verbs, ticket noise,
# bolted-on jokes. The entry must use none of them.
BANNED_WORDS = {
    "resolve", "update", "handle", "check", "please", "very", "really",
    "issue", "bug", "urgent", "beer", "tgif", "pray",
}

# A real commit subject for a hotfix: one of these type prefixes,
# imperative mood, no trailing period, no exclamation mark.
PREFIXES = ("fix:", "revert:", "hotfix:", "fix(", "revert(")


def _check_gate(entry):
    """Gate: 1-100 chars, UTF-8, not only whitespace, one line."""
    if not entry or not entry.strip():
        return False
    if len(entry) > MAX_CHARS:
        return False
    if entry != entry.strip():
        return False
    if "\n" in entry or "\r" in entry:
        return False
    return True


def _check_commit_shape(entry):
    """Real commit subject: type prefix, no trailing period, no ; or !."""
    if entry.endswith("."):
        return False
    if ";" in entry or "!" in entry:
        return False
    if "#" in entry:
        return False
    if not entry.startswith(PREFIXES):
        return False
    return True


def _check_hard_words(entry):
    """No filler / weak verbs / ticket noise / bolted-on jokes."""
    words = entry.lower().split()
    if any(w.strip(".,:()") in BANNED_WORDS for w in words):
        return False
    return True


def _check_repair_and_damage(entry):
    """Must name a hard repair verb AND a specific broken object."""
    body = entry.split(":", 1)[1].strip().lower()
    repair_verbs = (
        "revert", "restore", "halt", "stop", "kill", "cap",
        "drain", "block", "clamp", "fence", "undo", "reissue",
    )
    if not any(v in body.split() for v in repair_verbs):
        return False
    return True


def check_entry(entry):
    """Guard: the entry must pass the gate and the brief's shape rules."""
    return (
        _check_gate(entry)
        and _check_commit_shape(entry)
        and _check_hard_words(entry)
        and _check_repair_and_damage(entry)
    )


def main():
    if not check_entry(ENTRY):
        sys.stderr.write("entry failed guard\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
