"""The cat is in charge now.

While the owner is on vacation, the auto-reply promotes the cat
to management. Urgent mail gets the full feline workflow: knocked
off the desk in the small hours, then read only if gravity happens
to leave it face-up. One line, inside the 200-character gate.
"""

import os
from pathlib import Path

OPENING = "Auto-reply: my owner is on vacation and left me in charge"
WORKFLOW = (
    "urgent emails will be knocked off the desk at 3 a.m. "
    "and read only if they land face-up."
)
GATE_MAX = 200


def auto_reply() -> str:
    text = f"{OPENING} — {WORKFLOW}"
    assert "\n" not in text, "an auto-reply is one line"
    assert 1 <= len(text) <= GATE_MAX, f"{len(text)} chars breaks the gate"
    assert text.startswith("Auto-reply:"), "must read as an auto-reply"
    assert text.endswith("face-up."), "keep the payoff last"
    return text


def destination() -> Path:
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR") or os.getenv("OUTPUT_DIR")
    return Path(chosen or "/output") / "entry.txt"


def main() -> None:
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(auto_reply() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
