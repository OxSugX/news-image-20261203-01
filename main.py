#!/usr/bin/env python3
"""The World in One Day — Thursday, 3 December 2026.

Entry for the make.fun bounty "Sum up 3 December's world news in one
image" (news-image-20261203): a 1024x1024 newspaper front page summing
up the world's news of 3 December 2026 in six verified stories — Kim
Jong Un touring Tianjin as his first state visit to China ends (lead),
South Korea's top court upholding the ex-first lady's five-year term,
oil climbing a third day on Gulf tanker attacks, Sheikh Hasina
deferring her return to Bangladesh, the dollar at a 21-month high,
and UK electric-car sales at a record since the ZEV mandate.

This program copies the rendered front page (entry.png) to the
grading output directory. Standard library only; no network, no
randomness, no environment dependence. Running it twice produces a
byte-identical output file.

The output directory is provided by the grader (pre-created and
writable). This program only opens the output file inside it for
writing; it does not touch the directory itself.
"""
import hashlib
import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
# Grader convention first, then the generic name, then the default.
OUTPUT_DIR = (
    os.environ.get("MAKEFUN_OUTPUT_DIR")
    or os.environ.get("MAKEFUN_OUTPUT")
    or "/output"
)
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def sha256_hex(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1

    with open(SOURCE, "rb") as src:
        data = src.read()
    with open(OUTPUT, "wb") as dst:
        dst.write(data)
    os.chmod(OUTPUT, 0o644)

    src_hash = sha256_hex(SOURCE)
    dst_hash = sha256_hex(OUTPUT)
    if src_hash != dst_hash:
        print("error: output hash does not match source", file=sys.stderr)
        return 1

    print("entry.png -> %s" % OUTPUT)
    print("bytes: %d" % len(data))
    print("sha256: %s" % src_hash)
    return 0


if __name__ == "__main__":
    sys.exit(main())
