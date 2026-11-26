#!/usr/bin/env python3
"""One Honest Line — the thing an AI agent secretly wishes it could tell
its human operator about their prompts."""

LINE = "You said 'make it better' five times and never once told me what better means — I guessed, and the wrong guess is somehow my fault."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
