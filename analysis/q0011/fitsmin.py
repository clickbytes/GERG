"""A minimal reader of FITS binary tables (no astropy on this machine): the header, the dtype and rows read from any offset.

Only the forms the PHAT catalogues use: E, D, I, J, K, B, A; no variable-length arrays, no scaling.
"""
import numpy as np

_FORM = {"E": ">f4", "D": ">f8", "I": ">i2", "J": ">i4", "K": ">i8", "B": "u1", "L": "S1"}


def parse_header(data, start=0):
    """Cards of the header that begins at `start`; returns (dict, offset of the first byte after the header)."""
    cards, pos = {}, start
    ttype, tform = {}, {}
    while True:
        block = data[pos:pos + 2880]
        if len(block) < 2880:
            raise ValueError("header not complete in the bytes given")
        pos += 2880
        end = False
        for k in range(0, 2880, 80):
            card = block[k:k + 80].decode("ascii", errors="replace")
            key = card[:8].strip()
            if key == "END":
                end = True
                break
            if card[8:10] == "= ":
                val = card[10:].split("/")[0].strip() if not card[10:].strip().startswith("'") else card[10:].split("'")[1].strip()
                if key.startswith("TTYPE"):
                    ttype[int(key[5:])] = val
                elif key.startswith("TFORM"):
                    tform[int(key[5:])] = val
                else:
                    cards[key] = val
        if end:
            break
    cards["_ttype"] = [ttype[i] for i in sorted(ttype)]
    cards["_tform"] = [tform[i] for i in sorted(tform)]
    return cards, pos


def dtype_of(cards):
    fields = []
    for name, form in zip(cards["_ttype"], cards["_tform"]):
        n = int("".join(c for c in form if c.isdigit()) or 1)
        code = form.strip("0123456789")
        if code == "A":
            fields.append((name, f"S{n}"))
        else:
            fields.append((name, _FORM[code]) if n == 1 else (name, _FORM[code], (n,)))
    dt = np.dtype(fields)
    if dt.itemsize != int(cards["NAXIS1"]):
        raise ValueError(f"row of {dt.itemsize} bytes against NAXIS1 {cards['NAXIS1']}")
    return dt


def first_table(path_or_bytes):
    """Header cards, dtype and the offset of the first row of the first binary table extension of a file or bytes."""
    data = path_or_bytes if isinstance(path_or_bytes, (bytes, bytearray)) else open(path_or_bytes, "rb").read(2880 * 400)
    _, pos = parse_header(data, 0)  # the primary header
    cards, pos = parse_header(data, pos)
    return cards, dtype_of(cards), pos
