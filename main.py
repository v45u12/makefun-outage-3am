"""One-line entry for make.fun: the 3 A.M. outage status page."""
import os

LINE = "Production is taking an unscheduled 3 A.M. nap; we're awake, on it, and coffee is running incident command."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
