"""Fast run-length decoder: letter+count pairs in, expanded letters out.

Strategy: one C-level regex split on the digit runs separates letters from
counts, then map() drives int conversion and bytes multiplication entirely
in C, avoiding a Python-level loop over up to 100,000 pairs.
"""

from os import listdir
from re import compile as _compile

_split = _compile(rb"(\d+)").split


def decode(data: bytes) -> bytes:
    parts = _split(data)
    # parts alternates letter, count, letter, count, ..., trailing junk
    # (the final newline lands in the last letter slot and map stops at
    # the shorter counts sequence, so it is never emitted).
    return b"".join(map(bytes.__mul__, parts[::2], map(int, parts[1::2])))


def main() -> None:
    try:
        name = listdir("/input")[0]
    except (FileNotFoundError, IndexError):
        # Local fallback: stdin -> stdout, same byte-exact format.
        import sys

        sys.stdout.buffer.write(decode(sys.stdin.buffer.read()) + b"\n")
        return
    with open("/input/" + name, "rb") as fh:
        result = decode(fh.read())
    # Adjacent pairs may repeat a letter (a2a3 -> aaaaa); the split/map
    # pipeline handles that naturally since pairs are never merged.
    with open("/output/" + name[:-2] + "out", "wb") as fh:
        fh.write(result)
        fh.write(b"\n")


if __name__ == "__main__":
    main()
