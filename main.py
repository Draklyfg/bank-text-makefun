import os

ENTRY = "2:14 AM: $612.48 just left for a neon LIVE LAUGH LOSE sign. Congratulations, we are now a casino with direct deposit."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
