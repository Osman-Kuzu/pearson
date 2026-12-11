# pearson

Pearson correlation, population form. Divide by `n`, not `n - 1`.

```python
import pearson

pearson.pearson([1.0, 2.0, 3.0], [3.0, 5.0, 7.0])  # 1.0
```

`python pearson.py` prints a value that is `1.0` up to floating-point noise:

```
0.9999999999999999
```

The test uses `assertAlmostEqual` against `1.0`.

## What it does

Each series is centered and divided by its population standard deviation. The result is the mean of the products of those z-scores, which lands in `[-1, 1]`.

The two series must be the same length and at least length 2. A constant series has variance 0 and raises `ValueError`.

## Run the tests

```
python -m unittest test_pearson.py
```

## Limits

Two series, Pearson only. No Spearman and no correlation matrix. Both are unchecked in `ROADMAP.md`. Standard library only.

MIT.
## Arguments

```
python pearson.py 1,2,3 3,5,7
```

```
0.9999999999999999
```

That is 1, up to the last bit of the float multiply. No arguments still prints the example above.

`spearman` ranks both series, averaging ties, then calls `pearson` on the ranks. The same line returns `0.9999999999999999`.
