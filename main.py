import os

LINE = (
    "Bitcoin $52,350 next Friday (Dec 18): nine down weeks crowded shorts into "
    "the Dec 18 quarterly expiry, where dealer hedging turns covering "
    "into a squeeze."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
