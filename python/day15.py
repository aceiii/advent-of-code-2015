#!/usr/bin/env python3

import sys
from math import prod
from functools import itemgetter
from collections import defaultdict


def parse_line(line):
    obj = {}
    line = line.strip()
    name, rest = line.split(':')
    props = rest.split(',')
    for prop in props:
        key, val = prop.strip().split(' ')
        obj[key.strip()] = int(val.strip(), 10)
    return name.strip(), obj


def parse(lines):
    ingredients = {}
    for line in lines:
        key, value = parse_line(line)
        ingredients[key] = value
    return ingredients


def calc_score(counts, ings):
    props = [0 for _ in list(ings.values())[0]]
    for name, count in counts.items():
        for idx, p in enumerate(ings[name]):
            props[idx] += count * p
    props = map(lambda x: max(x, 0), props)
    return prod(props)


def part1(lines):
    ingredients = parse(lines)
    names = list(ingredients.keys())
    props = list(set([v for k in ingredients.values() for v in k]))
    props.remove('calories')

    ings = {name: tuple(ingredients[name][p] for p in props) for name in names}
    curr = {name: 1 for name in names}
    for _ in range(100 - len(names)):
        nums = []
        for name in names:
            c = dict(curr)
            c[name] += 1
            n = calc_score(c, ings)
            nums.append((c, n, name))
        nums.sort(key=itemgetter(1), reverse=True)
        curr, ans, _ = nums[0]
    return ans


def part2(lines):
    pass


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

