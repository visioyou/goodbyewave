import os

ENTRY = (
    "For six years on this route, you've waved at your stop — slow, sad, "
    "like a lover saying goodbye through a train window — never like you "
    "meant 'stop,' so today I finally believed you, kept driving, and "
    "waved back."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
