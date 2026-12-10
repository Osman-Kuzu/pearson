"""pearson

A scatter can hide whether two series move together. pearson is the population correlation.

Standard library only. No network calls.
"""
import math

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

def main():
    print(pearson([1.0, 2.0, 3.0], [3.0, 5.0, 7.0]))


if __name__ == "__main__":
    main()
