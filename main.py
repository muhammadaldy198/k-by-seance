import os

TEXT = (
    "Your three paragraphs arrived mid-séance in my aunt's basement; "
    "the planchette dragged my hand past GOODBYE, tapped NO twice, "
    "then stopped on K — I wasn't replying, I was being outvoted "
    "by your grandmother."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280 and "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
