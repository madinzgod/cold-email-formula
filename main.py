"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable, copy-paste cold email formula (<=1000 chars) to
/output/entry.txt: subject variants, a personalized opener template,
one clear call to action, and a follow-up message.

Usage:
    python3 main.py                 # writes /output/entry.txt
    from main import ENTRY, write_entry
    write_entry("/tmp/entry.txt")   # write the formula anywhere
"""

import os

ENTRY = """SUBJECT (pick 1):
1. {{first_name}}, quick idea for {{company}}
2. {{company}} + {{result}}?
3. {{trigger}} at {{company}}?

Hi {{first_name}},

Saw {{company}} {{trigger: just hired / launched / expanded}} — teams at that stage usually hit {{pain_point}}. We help {{peer_type}} get {{result}} without {{common_cost}}, e.g. {{peer_company}} saw {{proof_number}} in {{timeframe}}.

Worth a look? I can send a 2-minute teardown of how it'd work for {{company}} — no deck, no pitch call.

Just reply "send" and it's yours.

— {{your_name}}, {{product}}

FOLLOW-UP (3 days later):
{{first_name}}, floating this up — want the 2-minute teardown for {{company}}, or should I close the loop? Reply "send" or "close" and I'll do exactly that."""

__all__ = ["ENTRY", "write_entry", "main"]


def write_entry(path="/output/entry.txt"):
    """Write the formula to *path*, creating parent dirs. Returns path."""
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip(), "gate: 1-1000 chars"
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY.strip())
    return path


def main():
    out = write_entry()
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
