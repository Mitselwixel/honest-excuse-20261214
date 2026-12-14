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
    # newline="\n" keeps the file a single LF-terminated line on any
    # platform, and stripping first guards against a stray trailing
    # newline ever creeping into LINE and producing a blank second line.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE.rstrip("\r\n") + "\n")


if __name__ == "__main__":
    main()
