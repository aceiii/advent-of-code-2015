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


cache = {}
def make_combos(items, target):
    if target in cache:
        return cache[target]

    if target == 0:
        z = tuple(0 for _ in items)
        return set([z])

    s = set()
    for idx, item in enumerate(items):
        if item > target:
            continue

        n = target - item

        for c in make_combos(items, n):
            cc = list(c)
            cc[idx] += 1
            s.add(tuple(cc))

    cache[target] = s
    return s


def calc_score2(counts, ingredients, names, props):
    score = []
    for prop in props:
        p = 0
        for idx, name in enumerate(names):
            p += counts[idx] * ingredients[name][prop]
        score.append(p)

    score = [max(0, s) for s in score]
    return prod(score)


def part2(lines):
    ingredients = parse(lines)
    names = list(ingredients.keys())
    props = list(set([v for k in ingredients.values() for v in k]))
    props.remove('calories')

    cals = [ingredients[n]['calories'] for n in names]
    a = make_combos(cals, 500)
    b = [aa for aa in a if sum(aa) == 100]

    return max(calc_score2(bb, ingredients, names, props) for bb in b)


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

