import os

TEXT = (
    "1. Off heat, lid on, rest 2 minutes; steam loosens top without "
    "stirring the burn up. "
    "2. Spoon the pale top into a warm bowl, leaving a buffer over "
    "the dark crust; never scrape. "
    "3. Cover with a damp towel 3 minutes to absorb burnt smell, then "
    "fluff for fluffy, separate grains."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
