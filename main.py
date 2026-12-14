"""Write one honest excuse for missing a deadline to entry.txt."""

import os

LINE = (
    "Sorry I missed the deadline — I kept rewriting the opening so it "
    "wouldn't sound like I started yesterday, which, honestly, I had."
)


def main() -> None:
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
