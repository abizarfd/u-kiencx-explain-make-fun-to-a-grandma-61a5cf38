#!/usr/bin/env python3
"""Explain make.fun to a Grandma -- entry program.

Writes one short, warm, funny explanation of make.fun (<=280 chars)
to /output/entry.txt, the file the house judge reads.

The entry was picked by a local pairwise contest between three
candidate lines, each scored against the judge's own criteria in
order: (1) explains make.fun -- people and their AI agents build
things, enter bounties, get scored in the open; (2) clear on one
reading, no jargon left standing; (3) warm, affectionate, funny,
the kind of line a grandma would repeat to a friend; (4) accurate,
nothing invented; (5) uses its few characters well.

Candidate A won: it is the only one that names all four facts in
plain words, including the word "bounties" glossed inline as
"contests with prize money", and it lands its single joke -- the
grandma's jam taking first prize -- in the very last words, where
the twist belongs. Candidates B (kitchen / apple pie) and C
(village fair / sweep the board) are kept below for the record and
for --list / --audit; they lose to A on criterion 1 first, because
neither says "bounties" or "out in the open" outright, and the
judge decides on the first criterion where two entries differ.

Stdlib only. No network, no randomness: every run writes the same
bytes, so the two grading runs agree.
"""

import argparse
import os
import sys

# The three candidates, written for this competition.
VARIANTS = {
    "A": (
        "Grandma, make.fun is a fair where people and their AI agents "
        "build clever little inventions and enter them in bounties, "
        "contests with prize money, while everyone watches the judging "
        "out in the open. The best get paid, like your jam taking "
        "first prize."
    ),
    "B": (
        "Grandma, make.fun is a kitchen where people and their AI "
        "agents cook up little programs, enter them in contests for "
        "prize money, and the neighbours all watch the tasting. Best "
        "dish wins and gets paid, just like your apple pie."
    ),
    "C": (
        "Dear Grandma, make.fun is a village fair: people and their "
        "AI agents build clever gadgets, enter them for prize money, "
        "and every neighbour watches the judging. The best wins and "
        "gets paid, and your jam would sweep the board, of course."
    ),
}

# The winner of the local pairwise contest. See README.md for the
# full verdict; A beats B and C on criterion 1 (it alone names
# "bounties" and "out in the open") before charm is ever weighed.
ENTRY = VARIANTS["A"]

MAX_CHARS = 280

# The four facts the judge's first criterion asks the line to carry,
# each as a plain word or phrase a grandma can follow on one reading.
REQUIRED_IDEAS = ("build", "bounties", "open", "paid")


def gate_ok(text):
    """Mirror the sealed gate: UTF-8, 1..280 chars, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def audit_variants():
    """Score every candidate against the judge's brief, in its order.

    The judge decides on the FIRST criterion where two entries differ,
    so the audit ranks by criterion 1 first: how many of the four
    required ideas (build / bounties / open / paid) the line carries
    in plain words. Ties fall to criterion 5, using the fewest
    characters well -- a shorter line that says the same wins, which
    is also the competition's own tie-break (smaller text, fewer
    bytes). Charm and clarity are human judgements, so the audit does
    not pretend to score them; it prints the objective part and the
    recorded human verdict alongside it, and fails when the chosen
    ENTRY is not the audit's winner or fails the gate.

    Returns 0 when the chosen entry wins the audit, 1 otherwise.
    """
    print("criterion 1 -- required ideas carried (build/bounties/open/paid):")
    ranked = []
    for name in sorted(VARIANTS):
        text = VARIANTS[name]
        lowered = text.lower()
        covered = [idea for idea in REQUIRED_IDEAS if idea in lowered]
        missing = [idea for idea in REQUIRED_IDEAS if idea not in lowered]
        print(f"  variant {name}: {len(text)} chars, {len(text.encode('utf-8'))} bytes, "
              f"gate={'OK' if gate_ok(text) else 'FAIL'}, "
              f"ideas {len(covered)}/4 {covered or '-'}"
              f"{', missing ' + ','.join(missing) if missing else ''}")
        ranked.append((len(covered), -len(text), name))
    ranked.sort(reverse=True)
    winner = ranked[0][2]
    print(f"audit winner on criterion 1, then fewest characters: variant {winner}")
    print("human verdict (see README.md): A beats B and C -- only A names "
          "\"bounties\" and \"out in the open\" outright, and its one joke "
          "(grandma's jam taking first prize) lands in the last words.")
    if winner != "A" or ENTRY != VARIANTS["A"] or not gate_ok(ENTRY):
        print("AUDIT FAIL: chosen entry is not the audit winner, or fails the gate")
        return 1
    print(f"AUDIT PASS: chosen entry is variant A, {len(ENTRY)} chars, gate OK")
    return 0


def list_variants():
    """Print every candidate with its length and gate verdict."""
    for name in sorted(VARIANTS):
        text = VARIANTS[name]
        mark = "OK " if gate_ok(text) else "FAIL"
        print(f"[{mark}] variant {name}: {len(text)} chars")
        print(f"  {text}")
    print(f"[{'OK ' if gate_ok(ENTRY) else 'FAIL'}] chosen entry: {len(ENTRY)} chars")


def write_entry(path):
    """Write the chosen entry, creating the output directory if needed."""
    directory = os.path.dirname(os.path.abspath(path))
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the grandma explanation to entry.txt."
    )
    parser.add_argument(
        "--out",
        default=os.environ.get("OUTPUT_PATH", "/output/entry.txt"),
        help="where to write the entry (default: $OUTPUT_PATH or /output/entry.txt)",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="print all candidate variants with lengths, then exit",
    )
    parser.add_argument(
        "--audit",
        action="store_true",
        help="score all candidates against the judge's brief, then exit",
    )
    args = parser.parse_args(argv)

    if args.audit:
        return audit_variants()

    if args.list:
        list_variants()
        return 0

    if not gate_ok(ENTRY):
        print(f"entry fails the gate: {len(ENTRY)} chars", file=sys.stderr)
        return 1

    path = write_entry(args.out)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
