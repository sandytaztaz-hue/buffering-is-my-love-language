import os

LINE = (
    "I die at 11:47 every night because you only touch me to unplug me "
    "in anger, then let the cat sleep on my vents and call me unreliable."
)


def main():
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 280
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {path}")


if __name__ == "__main__":
    main()
