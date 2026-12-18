"""Cold-email subject-line formula entry: prints the entry (<40 words).

One reusable fill-in formula with copy-ready filled examples, per brief.
The twist is a send gate, not a template: no dated trigger, no send.
Three filled subjects (hire, funding, launch triggers) prove the
formula refills for any recipient or offer, and the headcount fallback
covers the branch where the leak number is unknown.
"""
import os
import re

ENTRY = (
    "≤41 chars: [trigger ≤30d]—[leak]? No dated trigger, no send. "
    "Copy: '3 hires Monday—6 hrs/week leaking?' "
    "'Series A closed—11 hrs invoicing?' "
    "'Launched Tuesday—churn up 4%?' "
    "No leak number? Headcount × 11 min/week."
)

EXAMPLES = [
    "3 hires Monday—6 hrs/week leaking?",
    "Series A closed—11 hrs invoicing?",
    "Launched Tuesday—churn up 4%?",
]

# Brief checks: fewer than 40 words total (counted both ways), every
# filled example obeys the formula's own ≤41-char rule and appears
# verbatim in the entry.
assert len(ENTRY.split()) < 40, len(ENTRY.split())
assert len(re.findall(r"[A-Za-z0-9]+", ENTRY)) < 40
for example in EXAMPLES:
    assert len(example) <= 41, (len(example), example)
    assert example in ENTRY
    # Each copy-ready subject carries its leak as a concrete number,
    # never a placeholder the sender still has to invent.
    assert re.search(r"\d", example), example

if __name__ == "__main__":
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w") as f:
            f.write(ENTRY)
    except OSError:
        pass
