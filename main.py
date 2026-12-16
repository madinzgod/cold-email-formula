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

Saw {{company}} {{trigger: hired 3 reps / launched X / new market}} — that's when {{pain_point}} starts costing {{peer_type}} real money. We helped {{peer_company}} get {{result}} ({{proof_number}} in {{timeframe}}) without {{common_cost: extra headcount / switching tools}}.

Want that playbook for {{company}}? I'll send a 2-minute teardown for your team — no deck, no pitch call.

Reply "send" — in your inbox today.

— {{your_name}}, {{product}}
P.S. Not your area? A name helps — I'll owe you one.

FOLLOW-UP (day 3):
{{first_name}}, floating this up — teardown for {{company}}, or close the loop? Reply "send" or "close".

FILLED: "Saw Acme hired 3 reps — that's when pipeline gaps cost SaaS teams money. BetaCo booked 31% more meetings in 60 days, no extra headcount. Reply 'send'.\""""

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
