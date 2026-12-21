"""Fastest run-length encoder for make.fun.

Reads the only file in /input (one line of lowercase letters) and writes
its run-length encoding to the same-named file in /output: each maximal
run becomes the letter followed by its decimal length, with no
separators.  Python standard library only, bytes end to end.
"""

import os


def _has_double(data):
    """True if any two neighbouring bytes are equal.

    XORing the data, read as one little-endian integer, with itself
    shifted by one byte leaves a zero byte exactly where neighbours
    match (the top byte is the last letter, never zero), so one C-level
    scan for a zero byte settles it.
    """
    value = int.from_bytes(data, "little")
    return 0 in (value ^ (value >> 8)).to_bytes(len(data), "little")


def encode(data):
    """Return the run-length encoding of lowercase-letter bytes."""
    if not data:
        return b""

    # One huge run: check the head first so ordinary inputs pay only a
    # 64-byte comparison, then confirm the whole input in C.
    first = data[:1]
    if len(data) >= 64 and data[:64] == first * 64:
        if data == first * len(data):
            return first + str(len(data)).encode()

    # Every run of length 1: the answer is the input with a "1" after
    # each letter, built by two C-level slice assignments.  A short
    # sample gates the whole-input check, so mixed inputs (which show a
    # double letter almost immediately) skip it.
    sample = data[:2048]
    if not _has_double(sample) and (len(data) <= 2048 or not _has_double(data)):
        out = bytearray(2 * len(data))
        out[0::2] = data
        out[1::2] = b"1" * len(data)
        return out

    # General case: one pass over the bytes, appending precomputed
    # "letter+count" pieces for counts under 20, which dominate, then a
    # single join.  Longer counts fall back to formatting, so counts of
    # any size stay exact.
    table = [None] * 123
    for letter in range(97, 123):
        table[letter] = [bytes([letter]) + str(n).encode() for n in range(20)]

    parts = []
    append = parts.append
    previous = data[0]
    pieces = table[previous]
    count = 0
    for byte in data:
        if byte == previous:
            count += 1
        else:
            try:
                append(pieces[count])
            except IndexError:
                append(bytes([previous]) + str(count).encode())
            previous = byte
            pieces = table[byte]
            count = 1
    try:
        append(pieces[count])
    except IndexError:
        append(bytes([previous]) + str(count).encode())
    return b"".join(parts)


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        data = handle.read()
    # Strip whatever line end is present so it is never encoded.
    if data[-1:] == b"\n":
        data = data[:-1]
    if data[-1:] == b"\r":
        data = data[:-1]
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name, "wb") as handle:
        handle.write(encode(data))
        handle.write(b"\n")


if __name__ == "__main__":
    main()
