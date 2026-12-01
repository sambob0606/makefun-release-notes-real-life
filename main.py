from pathlib import Path

LINE = "v9.1.3: Known issue — snooze delays the alarm by 9 minutes and the consequences by none."


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
