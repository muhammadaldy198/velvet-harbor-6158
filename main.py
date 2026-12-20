# SPDX-License-Identifier: MIT
import os

TEXT = (
    "DO NOT TELL YOUR BROTHER about his surprise party Saturday. "
    "why is he replying. love, mom"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
