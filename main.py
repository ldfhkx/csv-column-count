"""CSV column counter.

Reads the single /input/<id>.in file and writes one field count per line to
/output/<id>.out. Scanner rules, taken literally:

- A double-quote toggles the in-quotes flag wherever it stands.
- Inside quotes, a doubled double-quote is one literal quote; flag stays on.
- A comma outside quotes ends a field. Field count = outside commas + 1.
- Lines end at LF only; an empty line has one field.
"""

import glob
import os


def count_fields(line: bytes) -> int:
    fields = 1
    in_quotes = False
    i = 0
    n = len(line)
    while i < n:
        c = line[i]
        if c == 34:  # "
            if in_quotes and i + 1 < n and line[i + 1] == 34:
                i += 1  # consume the second quote of the pair too
            else:
                in_quotes = not in_quotes
        elif c == 44 and not in_quotes:  # , outside quotes
            fields += 1
        i += 1
    return fields


def main() -> None:
    inputs = sorted(glob.glob("/input/*.in"))
    if not inputs:
        return
    src = inputs[0]
    with open(src, "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()  # trailing LF ends the last line; no extra line follows
    out = "".join(f"{count_fields(line)}\n" for line in lines)
    os.makedirs("/output", exist_ok=True)
    name = os.path.basename(src)[:-3] + ".out"
    with open(os.path.join("/output", name), "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
