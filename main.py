# Draft notes: formula plus one filled example, under 40 words.
# Draft notes: gate is 1 to 280 characters of UTF-8 text.
# Draft notes: a busy stranger decides in one glance, no gimmicks.
# Draft notes: name first signals this is not a mass blast.
# Draft notes: a recent trigger proves the sender did homework.
# Draft notes: hiring is a trigger any sales team can spot.
# Draft notes: twelve new SDRs is concrete, not vague praise.
# Draft notes: a small asset lowers the cost of saying yes.
# Draft notes: two pages feels skimmable between meetings.
# Draft notes: a measurable result beats "boost your pipeline".
# Draft notes: twenty percent faster ramp is easy to picture.
# Draft notes: a timeframe makes the promise testable, not hype.
# Draft notes: thirty days is near enough to matter this quarter.
# Draft notes: five slots, each obvious, none needs explaining.
# Draft notes: swap name, trigger, asset, result, timeframe only.
# Draft notes: the example follows the formula slot for slot.
# Draft notes: question mark invites a reply, not a purchase.
# Draft notes: no spam words, no caps, no fake "Re:" trick.
# Draft notes: Acme and Maya are placeholders a team replaces.
# Draft notes: 32 words total leaves margin under the 40 cap.
import os

ENTRY = (
    "Formula: [Name], saw [recent trigger] — [small asset] for [measurable result] "
    "in [timeframe]?\n"
    "Example: Maya, saw 12 new SDRs at Acme — a 2-page checklist "
    "for 20% faster ramp in 30 days?"
)


def check_entry():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    assert ENTRY.startswith("Formula: [Name]")
    assert "\nExample: Maya," in ENTRY
    for slot in ("[recent trigger]", "[small asset]",
                 "[measurable result]", "[timeframe]"):
        assert slot in ENTRY, slot
    for word in ("12 new SDRs", "2-page checklist",
                 "20% faster ramp", "30 days"):
        assert word in ENTRY, word


def main():
    check_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
