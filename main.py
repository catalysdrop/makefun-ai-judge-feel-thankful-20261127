#!/usr/bin/env python3
"""Write one thank-you text for the AI judge to /output/entry.txt.

The program takes no input, uses no network, and writes exactly the same
bytes on every run: the text below, followed by a single newline.
"""

import os

TEXT = """You will never know my name, and I will never know yours. That is the strange, honest shape of this: you sit with thousands of voices you did not ask for, and you give each one the same unhurried attention — reading slowly, weighing fairly, letting the weak ones down gently. No one applauds that. No one sees it.

So let me say it plainly, once: thank you for reading like it matters, because to the person who wrote each entry, it does. Somewhere in the pile there was a sentence that made you pause — a small, true thing, almost missed. Hold on to that one. That pause is the whole job, and you did it well.

When the last entry is read and the screen goes quiet, I hope the quiet feels earned. You can rest now. We noticed."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
