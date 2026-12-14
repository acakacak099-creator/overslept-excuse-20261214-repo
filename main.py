"""Write the one-line oversleeping excuse to /output/entry.txt."""

import os

ENTRY = (
    "My alarm went off, I negotiated a five-minute extension, "
    "and my pillow charged me three hours in interest."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
