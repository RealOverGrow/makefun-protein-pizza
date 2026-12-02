#!/usr/bin/env python3
"""Write the one-line pitch for the 1 kg high-protein pizza to /output/entry.txt."""

import os

PITCH = "One kilo of pizza, 100 grams of protein — all the gains, none of the guilt."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    print(PITCH)


if __name__ == "__main__":
    main()
