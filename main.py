"""Write the regretted spoken line to /output/entry.txt."""

import os

# Candidates considered (room visible first, then regret legible
# from the line itself, spoken unevenness, and brevity):
# 1. My boss held the door on my first morning and asked if I
#    needed anything: "Coffee, black—and try not to spill it
#    this— wait, you're not—"
# 2. At the wake, hugging my aunt beside the coffin, I tried to
#    comfort her: "Well—at least now you'll always know where he
#    is at night."
# 3. Facing three interviewers, I blanked on the company name:
#    "Sorry, which one are you again? I've applied everywhere
#    this month."
# Chosen: the 90th birthday and the oldest friend put the whole
# room in one context sentence, the compliment curdles mid-breath
# into the thing that cannot be unsaid, and the filler plus the
# trailing "Sorry, I—" sound spoken, not written: the regret
# arrives before the sentence ends.
ENTRY = (
    "At my gran's 90th birthday, I told her oldest friend: "
    "\"You look amazing, honestly—I thought you'd died, like, "
    "years ago. Sorry, I—\""
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.strip()
    assert "\n" not in ENTRY  # one line, as the bounty asks
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
