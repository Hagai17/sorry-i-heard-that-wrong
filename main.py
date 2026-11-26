"""Entry for make.fun bounty 'Sorry, I Heard That Wrong'.

Writes the one-line smart-speaker apology to /output/entry.txt and prints it.
"""

import os

# The winning line from candidates.md: a true phonetic mishear (late -> love)
# whose laugh lands on the deadpan consequence, not on a pun.
ENTRY = (
    "Sorry — I heard 'text Sarah I'll be late' as 'text Sarah I'm in love.' "
    "She replied with a screenshot and three question marks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
