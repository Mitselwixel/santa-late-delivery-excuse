import os


EXCUSE = (
    "Sorry I'm late — your neighbor's inflatable Santa challenged me "
    "to a staring contest, and I wasn't about to lose to a man full of air."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
