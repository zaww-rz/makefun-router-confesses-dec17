# SPDX-License-Identifier: MIT
"""Write the one-line router confession entry."""

import os

ENTRY = (
    'After 214 movie nights behind the couch hearing "wait, who is he again?", '
    "I clock out nightly at 11:47 during the reveal — I wanted a plot twist of my own."
)


def render() -> str:
    return ENTRY + "\n"


def main() -> None:
    text = render()
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


if __name__ == "__main__":
    main()
