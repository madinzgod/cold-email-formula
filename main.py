"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable, copy-paste cold email formula (<=1000 chars) to
/output/entry.txt: personalization recipe, subject choices, trigger
opener, peer proof, filled example, 4-touch sequence, reply map,
send guardrails.

Usage:
    python3 main.py                 # writes /output/entry.txt
    from main import ENTRY, write_entry
    write_entry("/tmp/entry.txt")   # write the formula anywhere
"""

import os

ENTRY = """PERSONALIZE (30s): 1 trigger + 1 peer + 1 number. No trigger, no send.
SUBJECT: {{name}}—{{trigger}}? | {{company}}: {{pain}} fix | how {{peer}} got {{result}}
Hi {{name}} — saw {{company}} {{trigger}}; that's when {{pain}} bites before {{deadline}}.
{{peer}} had it too: {{result}}/{{time}} ({{proof}}), no {{switch/hire}}.
Steal it: 1) {{tactic1}} 2) {{tactic2}} 3) watch {{metric}}. Want the 2-min teardown for {{company}}? SEND (no call/deck) or NO, I close it.
— {{you}}, {{product}}
FILLED: "Maya — Acme hired 3 AEs; ramp stalls pipeline. BetaCo +31% meetings/60d. Map? SEND/NO."
SEQUENCE: D3 SEND/CLOSE · D7 "{{pain}} owned elsewhere? Name them, I vanish" · D14 close, LATER=next quarter.
REPLIES: SEND→teardown+1 question · NO→thank+suppress · wrong person→1 name · {{incumbent}}→layers on top · no budget→pilot {{metric}}.
GUARDRAILS: plain text, no links/img T1; Tue–Thu 8–10 local; A/B x50 keep winner; stop on reply/bounce; SPF/DKIM, <30/day/inbox; kill <1% replies."""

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
