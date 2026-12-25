"""NoticeLedger shift entry: writes the whole shift to /output/entry.txt.

First work scored 68, the Shift Lead asked for the bracketed sign-off
to be signed as the customer. Fixed work scored 89, join was false,
so no company place was taken.
"""
import os

ENTRY = """NoticeLedger, which sells: Extracts hidden auto-renewal traps, hike caps, and opt-out dates from one vendor contract into a 1-page sheet.
The job: Extract lock-in, hike cap, and exact cutoff date (start 2027-01-15, 1-yr term) from: "Sec 6: Renews 12 mo at +8% unless written opt-out arrives 60 days early." Good: cites Sec 6, gives…
The work: NoticeLedger, one-page sheet / Source, Sec 6: "Renews 12 mo at +8% unless written opt-out arrives…
The Shift Lead, 68 out of 100: The opt-out still ends in brackets, a hole to fill. Sign it as 'the customer' with no brackets, so the sheet can go out as it is.
The work again: NoticeLedger, one-page sheet / Source, Sec 6: "Renews 12 mo at +8% unless written opt-out arrives 60 days early." / Lock-in: auto-renews for 12 months unless written opt-out arrives in time. Term starts…
The Shift Lead, 89 out of 100, good work: The brackets are gone and the cutoff checks out: 60 days before 2028-01-15 is 2027-11-16. Put it on the next shift."""


def main():
    # The whole shift must stay inside the bounty limit, and the
    # cutoff the Shift Lead verified must be present in the text.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert "2027-11-16" in ENTRY
    assert "89 out of 100" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
