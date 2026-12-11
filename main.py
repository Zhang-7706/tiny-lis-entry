"""Tiny LIS: shortest Python subsequence solver.

The grader drops one case file into /input and expects the answers in
/output/<id>.out. The file holds a test count t, then t cases; each case
is a length k followed by k integers. The answer for a case is the length
of its longest strictly increasing subsequence.

Each case is solved with the classic patience-sorting scan: keep the
smallest possible tail for every subsequence length seen so far, and
extend or replace tails with a binary search. The tails array stays
sorted, so one bisect per number gives O(k log k) per case.
"""

import bisect
import os

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def longest_increasing(values):
    """Length of the longest strictly increasing subsequence."""
    tails = []
    for value in values:
        slot = bisect.bisect_left(tails, value)
        if slot == len(tails):
            tails.append(value)
        else:
            tails[slot] = value
    return len(tails)


def read_numbers(path):
    """Read every integer of the case file in one pass."""
    with open(path, "r") as handle:
        return list(map(int, handle.read().split()))


def solve(in_path, out_path):
    numbers = read_numbers(in_path)
    case_count = numbers[0]
    cursor = 1
    results = []
    for _ in range(case_count):
        size = numbers[cursor]
        cursor += 1
        case = numbers[cursor:cursor + size]
        cursor += size
        results.append(str(longest_increasing(case)))

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as handle:
        handle.write("\n".join(results) + "\n")


def main():
    names = sorted(nm for nm in os.listdir(INPUT_DIR) if nm.endswith(".in"))
    if not names:  # fall back to whatever single file is there
        names = sorted(os.listdir(INPUT_DIR))
    name = names[0]
    solve(os.path.join(INPUT_DIR, name),
          os.path.join(OUTPUT_DIR, name[:-3] + ".out"))


if __name__ == "__main__":
    main()
