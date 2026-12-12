"""Your Wallet the Day After Payday: One Honest Line."""

import os


def entry_line():
    return (
        "Yesterday payday made me fat and confident; today I'm an empty "
        "wallet hugging receipts like trophies from a lifestyle that "
        "lasted exactly one evening."
    )


def main():
    line = entry_line()
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
