"""pearson

A scatter can hide whether two series move together. pearson is the population correlation.

Standard library only. No network calls.
"""
import math

import sys

def _z(xs):
    mu = sum(xs) / len(xs)
    var = sum((x - mu) ** 2 for x in xs) / len(xs)
    sd = math.sqrt(var)
    if sd == 0:
        raise ValueError("zero variance")
    return [(x - mu) / sd for x in xs]

def pearson(xs, ys):
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("shape")
    zx, zy = _z(xs), _z(ys)
    return sum(a * b for a, b in zip(zx, zy)) / len(xs)


def _ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    ranks = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + 1 + j + 1) / 2
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman(xs, ys):
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("shape")
    return pearson(_ranks(xs), _ranks(ys))


def main():
    if len(sys.argv) > 1:
        try:
            xs = [float(p) for p in sys.argv[1].split(",")]
            ys = [float(p) for p in sys.argv[2].split(",")]
            print(pearson(xs, ys))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python pearson.py XS YS\n")
            raise SystemExit(2)
        return

    print(pearson([1.0, 2.0, 3.0], [3.0, 5.0, 7.0]))



if __name__ == "__main__":
    main()
