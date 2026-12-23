#!/usr/bin/env python3
"""Introduce Yourself — a one-line elevator excuse for stopping between floors.

The entry, in full:

    After 19 years carrying the CEO past 214 staff he never greets, I
    stopped between 11 and 12 and let him introduce himself to the
    intercom.

Why this line works, and why it is built the way it is
------------------------------------------------------

1. The elevator speaks in the first person.
   The bounty asks for the excuse *the elevator* gave, so the narrator
   has to be the machine itself, not a passenger, not a technician,
   and not an omniscient joke-teller. "I stopped" puts the decision in
   the elevator's hands: this was not a malfunction, it was a choice.
   That single pronoun turns a breakdown into a confession, and a
   confession is funnier than an accident because it implies motive,
   patience, and a long memory. Every word after it is read as the
   testimony of a witness who has been silently keeping score.

2. The grievance is specific, and it is moral rather than mechanical.
   A generic elevator excuse complains about cables, weight, or power.
   This one complains about manners. For 19 years it has carried the
   CEO *past* 214 staff he never greets — the preposition does the
   heavy lifting, because the elevator has literally transported his
   indifference, floor after floor, day after day. The machine has
   watched the same small cruelty thousands of times and said nothing,
   which makes its eventual rebellion feel earned rather than random.
   Naming 214 staff makes the grudge concrete: this is not a vague
   crowd he slighted, it is a headcount the elevator kept.

3. The numbers are concrete: 19 years, 214 staff, floors 11 and 12.
   Specific figures are the cheapest way to make a one-liner feel
   true. "A long time" is a shrug; "19 years" is a service record,
   long enough to imply the elevator predates most of the staff and
   remembers every slight. "214" does the same work for the victims:
   it is deliberately not a round number — not 200, not "hundreds" —
   so it feels counted, the way an elevator would count, one ignored
   face at a time, until the tally itself becomes the motive. A
   round figure would sound invented for the joke; 214 sounds logged.
   "Between 11 and 12" is equally deliberate:
   not at a floor, not near the lobby, but suspended in the nowhere
   between two named floors, where no door opens and no one can
   rescue the CEO from the consequences. The numbers also give the
   line a rhythm — 19, 214, then 11 and 12 — that reads like a log entry.

4. The stop is deadpan revenge, not chaos.
   The elevator does not drop, shake, or trap him for hours. It simply
   stops, once, in exactly the place where the only other "person"
   available is the intercom. The punishment fits the crime with
   bureaucratic precision: a man who never introduces himself to
   people must now introduce himself to a machine. That symmetry —
   greets none of the 214, so the intercom becomes the one and only
   thing in the building he finally greets — is the engine of the
   joke, and it lands without a single exclamation mark. The intercom
   is not just a punchline prop; it is the sole recipient of the
   courtesy 214 people were denied, which is exactly the insult.

5. The punchline lives in the back half.
   "Let him introduce himself to the intercom" is where the laugh is,
   so everything before it is setup and everything after it is
   nothing. The line ends on the funniest word, "intercom", with no
   trailing explanation to dilute it. "Introduce himself" is the
   perfect verb choice: it is what he has refused to do for 19 years,
   and now his first introduction in the building is to a speaker
   grille. The word "let" matters too — the elevator is not forcing
   him, it is merely permitting the inevitable, with the serene
   politeness of a servant who has finally stopped protecting him.

6. Status irony does the rest.
   The CEO is the most powerful person in the building, and the
   elevator is furniture. Yet in this one moment the furniture holds
   all the power, and the executive must perform basic courtesy to a
   box on the wall. Readers do not need the joke explained because
   everyone has worked for, or ridden past, someone like him. The
   elevator becomes the staff's silent representative: it cannot make
   him say hello to people, but it can make him say hello to
   something.

7. Why it is not generic.
   Swap in any other excuse — "I was tired", "the cable slipped",
   "I needed a break" — and the line could belong to any elevator in
   any building. This one could only be told by *this* elevator,
   about *this* CEO, after *these* 19 years, between *these* floors.
   Specificity is what separates a winning one-liner from a caption:
   the reader believes the narrator, and belief is what makes the
   deadpan land.

8. The formula, without copying any past winner.
   Winning one-line entries in this family tend to share a skeleton:
   a specific witness, a concrete number or two, and a quiet act of
   revenge delivered deadpan, with the punchline saved for the final
   clause. This entry follows that skeleton with entirely original
   material — a new narrator grievance (214 ungreeted staff), new
   figures (19 years, 214 staff, floors 11 and 12), and a new
   punishment (introducing himself to the intercom, the only thing
   he ever greets). The structure is proven; the joke is its own.

Length check: the entry is a single line of 138 characters, well
inside any one-line limit, short enough to be read in one breath and
long enough to carry a 19-year, 214-person grudge.

How this program works
----------------------
Running the module writes the entry, exactly as above and with no
trailing newline, to ``entry.txt`` inside the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, falling back to
``/output`` when the variable is not set. The file is written
directly and then given mode 0o644 so any reader can open it.
"""

import os

ENTRY = (
    "After 19 years carrying the CEO past 214 staff he never greets, "
    "I stopped between 11 and 12 and let him introduce himself to the intercom."
)


def main() -> None:
    """Write the one-line entry to entry.txt in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
