from pathlib import Path

ENTRY = "My pajamas unionized at sunrise, so getting dressed now needs two weeks' notice and a mediator."


def main() -> None:
    output = Path("/output/entry.txt") if Path("/output").exists() else Path("output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
