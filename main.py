"""Funniest one-line excuse for being late.

Competition: u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab
Gate: write exactly one line, UTF-8, 1-200 characters, not only
whitespace, no newline, to /output/entry.txt.

Judge criteria (pairwise):
  (1) is a one-line excuse for being late;
  (2) funnier;
  (3) feels more human;
  (4) more original;
  (5) drier, more specific and surprising, not generic template.

Deliberately avoided mechanisms: elevator stopping at every floor
(already used by a sibling entry), traffic, alarm clocks, and
GPS / scenic-route / red-light templates.

Three genuinely different candidates, scored 1-5 per criterion:

A. Toddler hostage negotiation (shoes in a toy oven)
   "Sorry I'm late, my neighbor's kid hid my shoes in a toy oven
    and I had to give him juice boxes to get them back."
   (1) 5 - unmistakably a lateness excuse, cause and delay clear.
   (2) 5 - the ransom is the joke; it escalates in one breath.
   (3) 5 - sounds like something a sheepish person actually admits.
   (4) 5 - toy-oven shoe hostage-taking is not a stock excuse.
   (5) 4 - specific, but "kid" and "juice boxes" can get sharper.
   Total: 24/25

B. Cat as wardrobe critic
   "I was on time until my cat sat on my clean shirt and I had to
    wait for her to finish judging every other outfit I own."
   (1) 4 - clear excuse, though the delay is a bit passive.
   (2) 4 - "judging" lands, but cat-on-clothes is familiar.
   (3) 5 - very human; cat owners will nod.
   (4) 3 - cats sitting on things is a well-worn gag.
   (5) 3 - dry, but the scene is generic enough to be a template.
   Total: 19/25

C. Laundry-room sock investigation
   "My building's laundry room ate one sock and I spent twenty
    minutes investigating like it owed me money, which,
    emotionally, it did."
   (1) 4 - explains lateness, but investigating a sock is a choice.
   (2) 4 - "emotionally, it did" is a good dry button.
   (3) 4 - petty and believable.
   (4) 4 - fresher than B, though missing socks are common.
   (5) 4 - specific and dry, but no second character to bounce off.
   Total: 20/25

Winner: A. It is the only candidate with a tiny complete story -
a culprit, a hiding place, a negotiation, and a cost - and the
cost is where the laugh lives. B and C are one-note observations;
A has a transaction, which reads more human and more surprising.

Polish pass (before / after):
  Before: "Sorry I'm late, my neighbor's kid hid my shoes in a toy
           oven and I had to give him juice boxes to get them back."
  After:  see ENTRY below.
  What changed, and why:
  - "kid" -> "toddler": funnier and more damning - the negotiator
    who outplayed the speaker is barely verbal.
  - Added "again": one word of history; this is a recurring
    diplomatic incident, which is both drier and more human.
  - "give him juice boxes to get them back" -> "negotiating their
    release cost me two juice boxes and most of my dignity":
    "negotiating their release" borrows hostage language for shoes,
    "two" makes the ransom concrete, and "most of my dignity"
    is the dry self-own the first draft lacked - the speaker
    prices the humiliation instead of just reporting events.
  - Dropped the second "my" cluster and tightened to a single
    em-dash breath so it reads as spoken, not written.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

# Polished winner (candidate A; see docstring polish pass).
ENTRY = (
    "Sorry — my neighbor's toddler hid my shoes in his toy oven again, "
    "and negotiating their release cost me two juice boxes and most of my dignity."
)


def validate(value):
    """Return the validated line as str, or raise ValueError/TypeError.

    Accepts str or bytes. Bytes must decode as strict UTF-8; str must
    encode as strict UTF-8 (rejecting lone surrogates). The line must
    be MIN_CHARS..MAX_CHARS characters, contain non-whitespace, and
    contain no newline or carriage return.
    """
    if isinstance(value, bytes):
        text = value.decode("utf-8", errors="strict")
    elif isinstance(value, str):
        # Reject surrogates and anything not encodable as strict UTF-8.
        text = value.encode("utf-8", errors="strict").decode(
            "utf-8", errors="strict"
        )
    else:
        raise TypeError("entry must be str or bytes, got %r" % type(value))

    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline")
    return text


def main():
    line = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(line.encode("utf-8", errors="strict"))
    # chmod ONLY the output file, never the directory.
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        read_back = f.read()
    assert validate(read_back) == line
    assert read_back == line.encode("utf-8", errors="strict")


if __name__ == "__main__":
    main()
