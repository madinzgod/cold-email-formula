"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable, copy-paste cold email formula (<=1000 chars) to
/output/entry.txt: subject variants, personalized opener templates,
one clear call to action, follow-ups, and send rules.

Usage:
    python3 main.py                 # writes /output/entry.txt
    from main import ENTRY, write_entry
    write_entry("/tmp/entry.txt")   # write the formula anywhere
"""

import os

ENTRY = """SUBJECT (pick 1):
1. {{first_name}}, idea for {{company}}
2. {{company}} + {{result}}?
3. {{trigger}} at {{company}}?
4. {{peer_company}} fixed {{pain_point}} — how

Hi {{first_name}},
A: Saw {{company}} {{trigger}} — that's when {{pain_point}} starts costing {{peer_type}} money.
B: {{peer_company}} had your {{pain_point}} problem. The fix:
Triggers: hired {{n}} / launched {{x}} / raised {{round}} / new office / new {{role}}.
We helped {{peer_company}} get {{result}} ({{proof}} in {{timeframe}}), no {{common_cost: extra hires / tool switch}}.
Want that playbook? 2-min teardown for {{company}} — no deck, no pitch call. Reply "send".
— {{your_name}}, {{product}}
P.S. Wrong person? A name helps.

Day 3: {{first_name}}, floating this up — teardown or close the loop? "send"/"close".
Day 7: Assuming {{pain_point}} isn't a priority — closing your file. "later" = next quarter.

RULES: A/B 1+A vs 4+B, 50/50, keep winner. Plain text; no links/images touch 1. Tue–Thu 8–10am their time. One ask."""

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
