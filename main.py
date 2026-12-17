"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable, copy-paste cold email formula (<=1000 chars) to
/output/entry.txt: subject choices, a trigger opener, peer proof, a
filled example, objection handling, a 4-touch sequence, send rules.

Usage:
    python3 main.py                 # writes /output/entry.txt
    from main import ENTRY, write_entry
    write_entry("/tmp/entry.txt")   # write the formula anywhere
"""

import os

ENTRY = """SUBJECT: {{name}}—{{trigger}}? | {{company}}: {{pain}} fix | how {{peer}} got {{result}}
Hi {{name}} — saw {{company}} {{trigger: hired/launched/raised}}; that's when {{pain}} bites before {{deadline}}.
{{peer}} had it too: {{result}} in {{time}} ({{proof}}), no {{switch/hire}}.
Steal it: 1) {{tactic1}} 2) {{tactic2}} 3) watch {{metric}}. Want the 2-min teardown mapped to {{company}}? Reply SEND (no call/deck) or NO and I close it.
— {{you}}, {{product}}
FILLED: "Maya — Acme hired 3 AEs; ramp stalls pipeline. BetaCo +31% meetings/60d. Want their map? SEND/NO."
P.S. Wrong owner? One name = thanks. On {{incumbent}}? Keep it; layers on top. "No budget"? Pilot on {{metric}} first.
D3: bump — SEND teardown / CLOSE ends it.
D7: {{pain}} owned elsewhere? Name them, I vanish.
D14: closing {{company}}'s file; LATER = next quarter.
RULES: 1 trigger+1 peer+1 number; plain text, no links/img T1; Tue–Thu 8–10 local; A/B subject+opener x50, keep winner; stop on reply/bounce; SPF/DKIM, <30/day/inbox."""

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
