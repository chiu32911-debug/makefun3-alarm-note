"""Write the alarm clock's excuse note (101 of 200 chars) to /output/entry.txt."""

import os

LINE = (
    "Dear boss: I rang twice, he negotiated five more minutes, "
    "and I am a clock, not a hostage negotiator."
)


def main() -> None:
    out_dir = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
