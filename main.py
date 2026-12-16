"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable, copy-paste cold email formula (<=1000 chars) to
/output/entry.txt: subject variants, personalized opener templates,
one clear call to action, follow-ups, a filled example, send rules.

Usage:
    python3 main.py                 # writes /output/entry.txt
    from main import ENTRY, write_entry
    write_entry("/tmp/entry.txt")   # write the formula anywhere
"""

import os

ENTRY = """SUBJECTS:
1. {{name}}, idea for {{company}}
2. {{company}} + {{result}}?
3. {{trigger}} at {{company}}?
4. {{peer_co}} fixed {{pain}} — how

Hi {{name}},
A: Saw {{company}} {{trigger}} — that's when {{pain}} starts costing {{peers}}.
B: {{peer_co}} had your {{pain}} problem. Fix:
Triggers: hired {{n}}/launched {{x}}/raised {{round}}/new office/new {{role}}.
FILLED: "Saw Acme hired 3 reps — pipeline gaps cost money. BetaCo +31% meetings/60 days. Reply 'send'."
We helped {{peer_co}} get {{result}} ({{proof}}/{{time}}), no {{cost: extra hires / tool switch}}.
Want that playbook? 2-min teardown for {{company}}, no deck/pitch call. Reply "send".
— {{you}}, {{product}}
P.S. Wrong person? A name helps. On {{incumbent}}? Keep it; this sits on top.

Day 3: {{name}}, floating this up — teardown or close? "send"/"close".
Day 7: Assuming {{pain}} isn't a priority — closing your file. "later" = next quarter.

RULES: A/B 1+A vs 4+B, keep winner. Plain text, no links/images touch 1. Tue–Thu 8–10am."""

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
