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

ENTRY = """SUBJECTS (pick 1):
1. {{first_name}}, quick idea for {{company}}
2. {{company}} + {{result}}?
3. {{trigger}} at {{company}}?
4. {{peer_company}} fixed {{pain_point}} — how

Hi {{first_name}},
A (trigger): Saw {{company}} {{trigger}} — that's when {{pain_point}} starts costing {{peer_type}} money.
B (peer): {{peer_company}} had your {{pain_point}} problem. What fixed it:
Triggers: hired {{n}} / launched {{x}} / raised {{round}} / new {{city}} office / new {{role}} / {{complaint}} reviews.

We helped {{peer_company}} get {{result}} ({{proof}} in {{timeframe}}), no {{common_cost: extra hires / tool switch}}.

Want that playbook? 2-minute teardown for {{company}} — no deck, no pitch call. Reply "send".
— {{your_name}}, {{product}}
P.S. Wrong person? A name helps; I'll owe you one.

FOLLOW-UP day 3: {{first_name}}, floating this up — teardown, or close the loop? "send" / "close".
Day 7 (breakup): Assuming {{pain_point}} isn't a priority — closing your file. Reply "later" for next quarter."""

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
