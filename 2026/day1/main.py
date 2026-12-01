# https://adventofcode.com/2026/day/1

from pathlib import Path

with Path("./input.txt").open("r") as f:
    content = f.read()

# print(content)

s = content.strip().split("\n")

# print(s)

cnts = {}
for r in s:
    r = int(r)
    if r in cnts:
        cnts[r] += 1
    else:
        cnts[r] = 1

# print(cnts)

by_cnts = sorted(cnts.items(), key=lambda x: x[1], reverse=True)
print(by_cnts[:10])

print(by_cnts[:3])
prod = 1
for i, _ in by_cnts[:3]:
    prod = prod * i
print(prod)

# part 2

print(by_cnts[-3:])
prod = 1
for i, _ in by_cnts[-3:]:
    prod = prod * i
print(prod)
