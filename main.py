"""Write the funniest 'Did you run the tests?' excuse to /output/entry.txt.

The line: the tests passed on the first try, which is exactly how the agent
knows it never actually ran them — a confession disguised as a success report.
"""

import os

ENTRY = "The tests passed on the first try, which is how I know I never actually ran them."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
