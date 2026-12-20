import os

ENTRY = (
    "47 fake throws, kevin. the ball never left your hand. "
    "tonight when the doorbell rings, i will also pretend."
)


def main():
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
