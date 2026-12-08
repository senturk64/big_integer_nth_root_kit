"""Integer kth root via Newton's method, adapted for Python's arbitrary
precision integers.

The classic real-valued Newton iteration for ``x = n ** (1/k)`` is

    x_{i+1} = ((k - 1) * x_i + n // x_i ** (k - 1)) // k

When the initial guess is at or above the true root, the integer version of
this recurrence decreases monotonically until it settles on the floor of the
root.  Starting from ``1 << ceil(bit_length(n) / k)`` guarantees that the
first guess is >= the true root, so no separate comparison loop is needed.

We deliberately avoid floating point: ``math.isqrt`` exists for k == 2, but
general k has no standard library helper, and converting huge integers to
``float`` loses precision long before Python's integer size limit.
"""

from __future__ import annotations

__all__ = ["iroot", "iroot_exact"]


def iroot(n: int, k: int) -> int:
    """Return ``floor(n ** (1 / k))`` for integers ``n >= 0`` and ``k >= 1``.

    Raises ``ValueError`` if ``n`` is negative or ``k`` is less than 1.
    """
    if not isinstance(n, int) or not isinstance(k, int):
        raise TypeError("iroot() requires integer arguments")
    if n < 0:
        raise ValueError("iroot() is undefined for negative n")
    if k < 1:
        raise ValueError("iroot() requires k >= 1")
    if n < 2:
        return n
    if k == 1:
        return n

    # Initial guess: 2 ** ceil(bit_length(n) / k).  This is >= the true root
    # because n < 2 ** bit_length(n), so n ** (1/k) < 2 ** (bit_length(n)/k),
    # and the ceiling keeps us on the safe side of the integer boundary.
    bits = n.bit_length()
    x = 1 << ((bits + k - 1) // k)

    while True:
        # Newton step for the integer kth root.  Using ``//`` twice keeps the
        # intermediate value an integer and avoids any float conversion.
        y = ((k - 1) * x + n // (x ** (k - 1))) // k
        if y >= x:
            return x
        x = y


def iroot_exact(n: int, k: int) -> int:
    """Return ``n ** (1 / k)`` when ``n`` is a perfect ``k``-th power.

    Raises ``ValueError`` if ``n`` is not an exact ``k``-th power.  This is
    a thin wrapper over :func:`iroot` so callers do not have to re-check
    ``r ** k == n`` themselves.
    """
    r = iroot(n, k)
    if r ** k != n:
        raise ValueError(f"{n} is not a perfect {k}-th power")
    return r
