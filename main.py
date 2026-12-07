"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.
One line, 1-280 UTF-8 characters.
"""

import os

JOKE = (
    "My AI agent apologised twice, cited a study that doesn't exist, "
    "then explained how it had already finished the task it never started."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
