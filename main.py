#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses (make.fun entry).

The brief: ONE line, one sentence -- the first thing a Wi-Fi router says
when it finally confesses why it dies at the worst moment every night.
Judged pairwise on, in order: on-subject confession; specific-and-absurd
grudge only a router that survived your movie nights would hold,
delivered deadpan; funnier as a real punchline; more surprising than
predictable; short enough to get in two seconds, no paragraph,
explanation, or list. Gate: /output/entry.txt is UTF-8, 1-280
characters, not only whitespace.

Drafting notes -- candidates considered and rejected:
- "I am tired and overheating, so I restart every night." Generic
  complaint, no grudge, no punchline; any appliance could say it.
- "You gave my password to every guest since 2018, so by movie night
  I am a public library with antennas." Funny image, but the death
  itself is only implied and the movie moment never lands.
- "I do not die during the finale; I install the firmware update you
  postponed 47 times, exactly when the killer is named." Specific and
  surprising, but it is a scheduling gag, not a grudge the router
  holds, and it only fits thriller nights.
- "You hid me behind the TV, taped over my blinking light, and still
  ask why I quit in the last five minutes." Router-specific, yet the
  complaints stack up as a list and the ending explains instead of
  punching.
- Neighbour-stealing-Wi-Fi and smart-fridge overload versions: both
  predictable, and the fridge version needs a device list to work.

Chosen line: the cat. A router is a warm, vented box, so a cat napping
on its vents from the opening credits is a physical cause of the
nightly overheating death, timed to the climax because that is when a
film-long nap has done its work. "She outranks you" turns the cause
into the grudge: the router is not broken, it has simply accepted the
household hierarchy, and the owner is below the cat. One sentence,
deadpan, every word load-bearing, readable in two seconds: 118
characters, 23 words, well inside the 280-character gate.

Pure stdlib, deterministic: the same line every run. The output path
defaults to /output/entry.txt and can be overridden with the
ENTRY_OUTPUT environment variable for local testing.
"""

import os
import sys

LINE = (
    "I die at the climax every night because your cat naps on my warm "
    "vents from the opening credits, and she outranks you."
)

MAX_CHARS = 280


def validate(text):
    """Enforce the gate plus the one-line, one-sentence shape."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-280 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if "  " in text or "\t" in text:
        raise ValueError("entry must use single spaces")
    if not text.endswith("."):
        raise ValueError("entry must be one finished sentence")
    body = text[:-1]
    for mark in ".!?":
        if mark in body:
            raise ValueError("entry must be a single sentence")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main():
    line = validate(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
