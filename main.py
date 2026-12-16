"""Write the cold email formula entry to /output/entry.txt."""

import os

ENTRY = """COLD EMAIL FORMULA — fill slots only (3 min/send)
SUBJECT pick 1: 1) [TASK: invoicing] still by hand? 2) Saw [TRIGGER: 3 hires] 3) [PEER: similar firm] cut [PAIN] [N]% 4) 12-min [OUTCOME] teardown?
OPENER: Hi [NAME], saw [TRIGGER: dated hire/launch/branch, e.g. Leeds branch opened Tue]. That usually makes [PAIN: e.g. weekend jobs invoiced Mon] cost [COST: hrs/$ weekly].
PITCH: [PRODUCT] does [JOB] in [TIME: 5 min/week]: [STEP1: capture], [STEP2: check], [STEP3: send]. No [FEAR: contract/migration]. Proof: [one true peer+number, e.g. 11 firms, £80/mo].
No trigger? Open with peer proof instead—never invent an event.
CTA (only ask): Reply 'send' for a 12-min teardown of your [PROCESS] Thu. No call; keep it either way.
FOLLOW-UP Day 3, same thread: [NAME]—close this, or send the teardown? Reply 1=send, 2=close. Either is fine.
EXAMPLE: 'Invoicing still by hand?' Hi Ana, saw van 2 start Mon; weekend jobs invoiced Mon cost ~4 hrs/week. [PRODUCT]=photo invoicing; same CTA.
"""


MAX_CHARS = 1000
REQUIRED_MARKERS = ("SUBJECT", "OPENER", "CTA", "FOLLOW-UP", "EXAMPLE")


def validate(entry: str) -> None:
    """Guard the gate contract: UTF-8 text of 1..1000 characters."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, cap is {MAX_CHARS}")
    missing = [marker for marker in REQUIRED_MARKERS if marker not in entry]
    if missing:
        raise ValueError(f"entry is missing sections: {', '.join(missing)}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
