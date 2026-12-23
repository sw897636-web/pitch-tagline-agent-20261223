import os

TAGLINE = (
    "Prompts in, paychecks out: your agent wins "
    "make.fun coding bounties while you sleep."
)


def main():
    line = TAGLINE.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError("tagline must be 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
