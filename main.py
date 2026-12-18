"""Out of office, under new management: the cat.

Design notes, second pass. The humour is a chain of custody
problem. First the handover is announced like a corporate memo,
then the inbox procedure turns out to involve gravity, a desk
edge, and a 3 a.m. inspection that no human requested. Keeping
the announcement dry makes the procedure land harder, so the
line is assembled from labelled beats rather than typed whole:
announcement, separator, procedure. If any beat drifts, the
checks below complain before anything reaches the output file.
"""

from dataclasses import dataclass
from os import environ
from pathlib import Path

CHAR_BUDGET = 200
SEPARATOR = " — "


@dataclass(frozen=True)
class Beat:
    """One labelled fragment of the auto-reply."""

    label: str
    words: str


BEATS = (
    Beat("handover", "Auto-reply: my owner is on vacation and left me in charge"),
    Beat(
        "procedure",
        "urgent emails will be knocked off the desk at 3 a.m. "
        "and read only if they land face-up.",
    ),
)


EXPECTED_ORDER = ("handover", "procedure")


def compose(beats=BEATS):
    """Join the beats in order and sanity-check the finished notice.

    Order matters: the memo-style handover must set up the desk
    procedure, never the other way round, so the labels are
    verified as well as the assembled wording.
    """
    if tuple(beat.label for beat in beats) != EXPECTED_ORDER:
        raise ValueError("beats out of order: handover must precede procedure")
    notice = SEPARATOR.join(beat.words.strip() for beat in beats)
    problems = []
    if "\n" in notice:
        problems.append("notice spilled onto a second line")
    if not notice.startswith("Auto-reply:"):
        problems.append("notice lost its auto-reply header")
    if not notice.endswith("face-up."):
        problems.append("gravity payoff is no longer last")
    if len(notice) > CHAR_BUDGET:
        problems.append(f"notice runs {len(notice)} chars, budget {CHAR_BUDGET}")
    if problems:
        raise ValueError("; ".join(problems))
    return notice


def output_path():
    """Where the harness expects the entry, honouring env overrides."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        if environ.get(variable):
            return Path(environ[variable]) / "entry.txt"
    return Path("/output/entry.txt")


def run():
    """Write exactly one line, newline-terminated, and nothing else."""
    payload = compose().encode("utf-8") + b"\n"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)


if __name__ == "__main__":
    run()
