# big_integer_nth_root_kit

Computes the integer floor of the kth root of an arbitrarily large integer.

```python
from big_integer_nth_root_kit import iroot, iroot_exact

# Floor of the 3rd root of a 300-digit number
n = 10**300
print(iroot(n, 3))

# Exact roots raise if the input is not a perfect power
try:
    print(iroot_exact(28, 3))
except ValueError as exc:
    print(exc)  # 28 is not a perfect 3-th power
```

## Why this exists

Python's standard library provides `math.isqrt` for square roots, but nothing
for higher roots.  The obvious workaround — `int(n ** (1 / k))` — silently
loses precision once `n` exceeds roughly 2^53, and can be off by one even for
smaller values because of floating-point rounding.  This library uses an
integer-only Newton iteration, so it stays exact at any size Python integers
can represent.

The trade-off is speed: the Newton loop performs a handful of big-integer
divisions, which is slower than a single floating-point exponentiation for
small inputs.  For inputs where `n` fits comfortably in a machine float, the
built-in `**` operator is faster; this library is for the cases where
correctness matters more than the last microsecond.

## Awkward edge

`iroot` treats `k = 1` as the identity and `n = 0` as zero regardless of `k`.
If you need `iroot(0, 0)` to mean something, that is not supported: `k` must
be at least 1, and `n` must be non-negative.  `iroot_exact` raises
`ValueError` for any input that is not a perfect kth power, including `0`
when `k != 1` (since `0 ** k == 0` only trivially).
