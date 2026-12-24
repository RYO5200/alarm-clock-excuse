# The Snooze Negotiation -- one guilty alarm clock, explaining itself.
# Revision: make the guilt explicit -- the clock snoozed itself,
# and the sleeper's sleep-negotiation is how it talked itself into it.
import os

LINE = (
    "I did ring at seven; then you negotiated in your sleep, and "
    "somehow I agreed to snooze myself till 9:30, take weekends "
    "off, and get dental."
)


def main() -> None:
    # Gate guard: one English line, 1-160 characters, no links,
    # spoken by the alarm clock about not waking its owner.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160, len(LINE)
    assert "http" not in LINE and "www." not in LINE, LINE
    assert "ring" in LINE and "snooze myself" in LINE, LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
