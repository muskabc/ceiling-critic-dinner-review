import os

LINE = (
    "One star: I screamed through the garlic bread's cremation while the chef "
    "stood on a chair fanning me with a tea towel, as if I were the dish "
    "that needed cooling."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
