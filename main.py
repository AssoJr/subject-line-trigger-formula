"""Cold-email subject-line formula entry: prints the entry (<40 words).

One reusable fill-in formula plus one filled example, per brief.
The twist is a send gate, not a template: no dated trigger, no send.
Every branch is labelled (3 triggers, 3 leak units, 1 fallback when
the leak number is unknown), so the formula refills for any recipient
or offer without going generic.
"""
import os
import re

ENTRY = (
    "Formula (≤41 chars): [dated trigger] + [leak number] + [pain]? "
    "Gate: no trigger ≤30 days, no send. "
    "Triggers: launch, hire, funding. Leaks: hours, dollars, churn. "
    "No number? Headcount × 11 minutes weekly. "
    "Example: “3 hires Monday—6 hrs/week leaking?”"
)

EXAMPLE = "3 hires Monday—6 hrs/week leaking?"

# Brief checks: fewer than 40 words total (counted both ways), the
# filled example obeys the formula's own ≤41-char rule.
assert len(ENTRY.split()) < 40, len(ENTRY.split())
assert len(re.findall(r"[A-Za-z0-9]+", ENTRY)) < 40
assert len(EXAMPLE) <= 41, len(EXAMPLE)
assert EXAMPLE in ENTRY

if __name__ == "__main__":
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w") as f:
            f.write(ENTRY)
    except OSError:
        pass
