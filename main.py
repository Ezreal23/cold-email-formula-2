import os

ENTRY = (
    "Formula: [Name], saw [company] [recent trigger]: "
    "[peer company] cut [metric] [X%]. Worth copying?\n"
    "Example: Maya, saw Northwind hired 12 reps: "
    "Bolt cut ramp time 38%. Worth copying?\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
