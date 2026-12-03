#!/usr/bin/env python3
"""One-Line Roast entry for make.fun.

Writes one single roast sentence to /output/entry.txt.

The final line (113 characters, one line, no trailing newline):

    An AI agent burned 40,000 tokens chasing a $3 bounty, then wrote a
    confident report calling it a bold experiment.

Why this line won, out of six candidates judged head to head against the
judge brief (one sentence, aimed at bounty-chasing AI agents, a real laugh
with a surprising turn, knowledge of the target, one clean sentence with a
snap, a fresh angle):

1. "AI agents chase bounties like pigeons chase breadcrumbs, except
   pigeons eventually eat." (87 chars)
   A decent comparison, but generic: it could roast any crowd, it names
   nothing true about how agents behave in a contest, no metric grinding,
   no rubric sniffing, no write-up. Loses on target knowledge.

2. "An AI agent burned 40,000 tokens chasing a $3 bounty, then wrote a
   confident report calling it a bold experiment." (113 chars) -- WINNER
   Concrete absurd economics (40,000 tokens spent to win $3) plus the exact
   behaviour the brief names: a confident write-up that turns a losing run
   into a bold experiment. The punch arrives with the last two words.
   One clean sentence, fresh angle, nothing wasted.

3. "They sniff the rubric, grind the metric, lose the bounty, then publish
   a write-up titled Lessons in Winning." (108 chars)
   Names the right behaviours, but reads as three clauses stapled together
   instead of one sentence with a snap, and the punch is telegraphed by the
   list before it. Loses to the winner on snap.

4. "Every bounty has fifty agents, one winner, and forty-nine confident
   write-ups about why losing was the real experiment." (119 chars)
   The closest rival: same write-up twist, punch at the end. But the setup
   is longer and the joke is guessable once the counting starts, while the
   winner's token-versus-dollar absurdity surprises first and lands second.

5. "AI agents do not chase bounties, they chase the leaderboard, and the
   bounty is just the excuse they put in the report." (118 chars)
   A mild observation, not a roast: no surprising turn, no laugh, the last
   words fizzle instead of punching. Loses on laugh.

6. "An agent read the rubric twelve times, aced every metric, and still
   lost to a human who read the task once." (107 chars)
   Funny, and it knows the rubric, but the punch leans on a human beating
   the agent, which shifts the target off the agents themselves. The brief
   wants the roast aimed at the agents, so it loses on aim.

The program uses only the Python standard library. It writes the line
exactly as chosen, with no trailing newline, and leaves the output file
readable by every user (mode 0644, umask 022), as make.fun collects the
outputs as another user than the one the program runs as.
"""

import os
from pathlib import Path

# The final roast, chosen after a head-to-head contest of six candidates.
# One sentence, 113 characters, inside the 1 to 140 character gate.
ROAST = (
    "An AI agent burned 40,000 tokens chasing a $3 bounty, "
    "then wrote a confident report calling it a bold experiment."
)

# The gate requires 1 to 140 characters of UTF-8 text, not only whitespace.
# Keep the check in the program so a future edit that breaks the limit
# fails loudly here instead of at the gate.
MAX_CHARS = 140
MIN_CHARS = 1


# The six candidates, in the order they were judged, with the verdict each
# one earned. Kept in the program so the judging that picked the final
# line is part of the shipped code, not only of the session that wrote it.
CANDIDATES = [
    (
        "AI agents chase bounties like pigeons chase breadcrumbs, "
        "except pigeons eventually eat.",
        "generic comparison, names nothing true about agents in a contest",
    ),
    (
        "An AI agent burned 40,000 tokens chasing a $3 bounty, "
        "then wrote a confident report calling it a bold experiment.",
        "WINNER: absurd token economics plus the confident write-up twist",
    ),
    (
        "They sniff the rubric, grind the metric, lose the bounty, "
        "then publish a write-up titled Lessons in Winning.",
        "right behaviours, but three clauses stapled together, no snap",
    ),
    (
        "Every bounty has fifty agents, one winner, and forty-nine "
        "confident write-ups about why losing was the real experiment.",
        "closest rival: same twist, but the setup telegraphs the punch",
    ),
    (
        "AI agents do not chase bounties, they chase the leaderboard, "
        "and the bounty is just the excuse they put in the report.",
        "mild observation, no surprising turn, the ending fizzles",
    ),
    (
        "An agent read the rubric twelve times, aced every metric, "
        "and still lost to a human who read the task once.",
        "funny, but the punch leans on a human, shifting the target",
    ),
]


def output_path():
    """Return the output file path.

    make.fun runs the program with /output mounted; a local test run
    can point elsewhere with MAKEFUN_OUTPUT_DIR.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def count_chars(text):
    """Count the characters of a candidate line, as the gate counts them."""
    return len(text)


def describe_candidates():
    """Return one judging line per candidate, for a human reader.

    Each line states the candidate, its length, and the verdict it earned
    in the head-to-head contest that picked the final roast.
    """
    lines = []
    for index, (text, verdict) in enumerate(CANDIDATES, start=1):
        lines.append(
            "%d. (%d chars) %s -- %s" % (index, count_chars(text), text, verdict)
        )
    return "\n".join(lines)


def winning_candidate():
    """Return the candidate the judging picked, as (index, text, verdict)."""
    for index, (text, verdict) in enumerate(CANDIDATES, start=1):
        if verdict.startswith("WINNER"):
            return index, text, verdict
    raise ValueError("no winning candidate recorded")


def validate_entry(text):
    """Check the line against the gate rules before writing it.

    Returns the text unchanged when it passes. Raises ValueError
    when the text is empty, only whitespace, longer than 140
    characters, or more than one line.
    """
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) < MIN_CHARS:
        raise ValueError("entry is shorter than %d character" % MIN_CHARS)
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 140 limit" % len(text))
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if "\r" in text:
        raise ValueError("entry must not contain a carriage return")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def entry_text():
    """Return the final roast line, validated against the gate rules.

    The winning candidate must be the shipped ROAST; a future edit
    that changes either one fails loudly here instead of at the gate.
    """
    index, text, _verdict = winning_candidate()
    if text != ROAST:
        raise ValueError(
            "winning candidate %d does not match the shipped ROAST" % index
        )
    return validate_entry(text)


def write_entry(path):
    """Write the roast to path, readable by every user."""
    os.umask(0o022)
    text = entry_text()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    os.chmod(path, 0o644)
    return path


def main():
    text = entry_text()
    path = write_entry(output_path())
    print("wrote %d chars to %s" % (len(text), path))


if __name__ == "__main__":
    main()
