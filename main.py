import os

LINE = (
    "Director, your $49 invoicing app rounded all 12 totals to zero, "
    "so refund it in full—zero was the only total it got right."
)


def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 139, len(line)
    assert line.endswith("."), line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
