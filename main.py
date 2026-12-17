"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable, copy-paste cold email formula (<=1000 chars) to
/output/entry.txt: fill-in bank, subject variants, trigger opener,
peer proof, steal-it play, filled example, copy-paste follow-ups,
reply map, send guardrails.

Usage:
    python3 main.py                 # writes /output/entry.txt
    from main import ENTRY, write_entry
    write_entry("/tmp/entry.txt")   # write the formula anywhere
"""

import os

ENTRY = """FILL: [trigger]=hiring/launch/funding/new leader; [pain]; [peer]+[result]; [metric]. No trigger, no send.
SUBJECTS: [Name], [trigger]? | [Company]'s [pain] | how [Peer] got [result]
Hi [Name] — saw [Company] [trigger]. Then [pain] bites before [deadline].
[Peer] had it too: [result] in [time], no [hire/switch] ([proof]).
Steal it: 1) [tactic] 2) [tactic] 3) track [metric]. Want my 2-min teardown for [Company]? Reply SEND — no call/deck. NO, I close it.
— [You], [Product] · P.S. Wrong person? One name helps.
EXAMPLE: "Maya — Acme hired 3 AEs; ramp stalls pipeline. BetaCo +31% meetings/60d. Map? SEND/NO."
FOLLOW-UP: D3 "Worth a look, or close it?" D7 "Who owns [pain]? One name, I vanish." D14 "Closing — LATER = next quarter."
REPLIES: SEND→teardown+1 question · incumbent→"layers on top, keep it" · no budget→pilot on [metric] · NO→thank+suppress.
RULES: text only, no links/img T1; Tue–Thu 8–10 local; A/B subjects x50, keep winner; stop on reply/bounce; <30/day/inbox; kill <1% replies."""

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
