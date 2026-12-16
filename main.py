"""Write one funny, realistic prediction about the world in 2030.

The entry is a single wholesome line, at most 160 characters, written
to /output/entry.txt where the grader reads it.
"""

import os

PREDICTION = (
    "In 2030, robot baristas will unionize for shorter shifts, and humans "
    "will cross the picket line just to make their own coffee badly."
)


def main() -> None:
    line = PREDICTION.strip()
    assert "\n" not in line, "prediction must be one line"
    assert 1 <= len(line) <= 160, f"prediction is {len(line)} characters"

    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
