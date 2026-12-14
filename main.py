#!/usr/bin/env python3
"""The Honest Excuse: one line to a boss for a missed deadline.

Brief: a small program producing one line -- the excuse a person
gives their boss for missing a deadline. The best lines are honest
in a way slightly too honest to be safe, funny rather than a
complaint. A judge compares entries pairwise, weighting funniness
first, then honesty, then how recognisable the working week is.

WIN METHOD -- three original candidates drafted in-session.
The field's obvious angles (meetings ate the week, "90% done since
Tuesday", tomorrow-me never showed, final_v2_REAL, "you said no
rush") are exactly what a thousand entrants will submit, so all
three candidates avoid them and make the honesty itself the twist:

A. "I finished it Tuesday, then spent three days making the
   summary sound like it had taken until Friday -- and the
   summary is what's late."
   Rejected: clever, but the joke is about paperwork theatre;
   it reads as a complaint about status updates, and the boss
   is given nothing to forgive.

B. "Honestly, I opened it at 4:12, saw it needed one decision
   from you, and chose to protect us both from that conversation
   until Monday."
   Rejected: too honest in the wrong direction -- it blames the
   boss, so it lands as an accusation, not an excuse that gets
   anyone off the hook.

C. "Sorry -- I finished it in 40 minutes on Wednesday, then
   spent two days waiting for a send time that wouldn't make
   you ask why everything else takes a week."
   CHOSEN: concrete numbers (40 minutes, Wednesday, two days),
   a fresh angle nobody else is using (the delay was deliberate
   self-preservation, not procrastination), and the twist lands
   last: sending early was the dangerous option. It confesses
   something slightly unsafe, flatters the boss's perceptiveness,
   and is recognisable to anyone who has paced their output.
"""

import hashlib
import os
import sys

LINE = (
    "Sorry \u2014 I finished it in 40 minutes on Wednesday, then "
    "spent two days waiting for a send time that wouldn't make "
    "you ask why everything else takes a week."
)

# Beats must appear in this order: apology, the fast finish, the
# deliberate wait, then the unsafe reason as the final twist.
BEATS = (
    "Sorry",
    "40 minutes on Wednesday",
    "two days waiting for a send time",
    "why everything else takes a week.",
)

# Stock excuse phrases the field will overuse; none may appear.
STALE = (
    "90%",
    "almost done",
    "no rush",
    "meetings",
    "tomorrow-me",
    "final_v",
    "blocker",
    "synergy",
)


def validate(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    # Pinned shape of the chosen line, so any accidental edit
    # fails loudly instead of shipping a different excuse.
    if len(line) != 154 or len(line.split()) != 30:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != "6e91e00afb7c8c2ab87847da36662592e0ac28bf155d12f9cda8414bf9128e34":
        raise ValueError("pinned digest changed")
    position = -1
    for beat in BEATS:
        found = line.find(beat)
        if found <= position:
            raise ValueError("beat out of order: " + beat)
        position = found
    lowered = line.lower()
    for phrase in STALE:
        if phrase in lowered:
            raise ValueError("stale phrase present: " + phrase)
    return line


def output_path():
    """Write where the grader looks, else beside the program."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return os.path.join(directory, "entry.txt")
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "entry.txt")


def main():
    line = validate(LINE)
    path = output_path()
    payload = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise ValueError("entry.txt read-back mismatch")
    digest = hashlib.sha256(written).hexdigest()
    print(line)
    print("chars={} words={} sha256={}".format(
        len(line), len(line.split()), digest), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
