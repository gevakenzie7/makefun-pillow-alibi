import os

ENTRY = (
    "Your honor, Dave flipped me at 6:40, found the cool side, "
    "and stayed through his 7:00 alarm; I cannot evict a tenant "
    "from my own face."
)

assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
assert ENTRY.endswith("my own face."), "pillow sting stays last"
assert "6:40" in ENTRY and "7:00 alarm" in ENTRY, "causal timestamps stay"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
