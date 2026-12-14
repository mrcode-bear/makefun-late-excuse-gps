"""The Funniest One-Line Excuse for Being Late.

One short line, at most 140 characters, that a real person could
actually send to a boss or friend, written to /output/entry.txt.
"""
import os

LINE = (
    "Sorry I'm late — traffic was so bad my GPS quit giving directions "
    "and switched to emotional support: 'You're doing great, just breathe.'"
)

assert 1 <= len(LINE) <= 140, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
