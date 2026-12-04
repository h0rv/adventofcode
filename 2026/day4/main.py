# https://adventofcode.com/2026/day/4

from itertools import permutations, product
from multiprocessing import Pool
from pathlib import Path

from tqdm import tqdm

with Path("./input.txt").open("r") as f:
    content = f.read()


def is_valid_instruction(barcode, instruction):
    full_instruction = instruction * (len(barcode) // len(instruction) + 1)

    # print(f"{barcode=}")
    # print(f"{instruction=}")
    # print(f"{len(instruction)=}")
    # print(f"{full_instruction=}")

    for b, i in zip(barcode, full_instruction):
        # print(b, i)
        if b == "?":
            continue
        if b == i:
            continue
        return False

    return True


def get_instruction(barcode):

    # if not barcode:
    #     return []

    uq_colors = set("".join(barcode)) - {"?"}

    if len(uq_colors) == 0:
        return ["r"]

    for r in range(1, len(barcode) + 1):
        for ps in permutations(barcode, r):
            p = "".join("".join(p) for p in ps)
            if all(ch == "?" for ch in p):
                # print("skipping")
                continue

            for colors in product(uq_colors, repeat=p.count("?")):
                p_wild = p
                for color in colors:
                    p_wild = p_wild.replace("?", color, 1)

                # print(f"{p=}")
                # print(f"{p_wild=}")
                # print(f"{colors=}")

                is_valid = is_valid_instruction(barcode, p_wild)
                if is_valid:
                    return p_wild


def get_instruction_pt2(barcode):

    uq_colors = set("".join(barcode)) - {"?"}

    if len(uq_colors) == 0:
        return ["r"]

    for instr_len in range(1, len(barcode) + 1):
        # print(instr_len)

        instr = ["?"] * instr_len
        for idx, ch in enumerate(barcode):
            if ch == "?":
                continue

            instr_idx = idx % instr_len

            if instr[instr_idx] != ch and instr[instr_idx] != "?":
                # invalid
                break

            instr[instr_idx] = ch

            # print(instr)

            if is_valid_instruction(barcode, "".join(instr)):
                return instr


def get_instruction_len(barcode):
    try:
        # return len(get_instruction(barcode))
        return len(get_instruction_pt2(barcode))
    except Exception as exc:
        exc.add_note(f"Failed barcode: {barcode!r}")
        raise


if __name__ == "__main__":
    tests = [
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
        ("??r?o?", 3),
        ("?rv?g?b?", 6),
        ("?rrro?", 4),
        ("vr?b?g?g", 8),
        ("?g???yyy", 7),
        # part 2
        ("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", 16),
    ]

    for b, exp in tests:
        print(b)
        il = get_instruction_len(b)
        print(f"{il=} == {exp=}")
        assert il == exp
        print("---")

    # part 1
    # barcodes = content.splitlines()
    # print(barcodes)
    # print(len(barcodes))
    # with Pool() as P:
    #     results = P.imap_unordered(get_instruction_len, barcodes)
    #     print(sum(tqdm(results, total=len(barcodes))))

    # part 2
    barcode = "".join(content.splitlines())
    print(get_instruction_len(barcode))
