"""Exercise 11: the data model / operator overloading.

NumPy arrays and PyTorch tensors are just classes with a lot of dunder methods.
Building a tiny Vector makes their semantics (broadcast-free version) obvious.
"""

import math
from collections.abc import Iterable, Iterator
from typing import overload


class Vector:
    """An immutable numeric vector.

    Required behaviour:
    - Vector([1, 2, 3]); Vector(range(3)); stores floats
    - len(v), iteration, v[i] indexing (int) and slicing (returns Vector)
    - repr: "Vector([1.0, 2.0])"
    - == compares element-wise with another Vector (False for other types)
    - v + w, v - w (same length, else ValueError)
    - v * scalar and scalar * v
    - v @ w  -> dot product (float)
    - abs(v) -> Euclidean norm; v.normalized() -> unit Vector (ValueError for zero vector)
    - hashable (so it can be a dict key)
    """

    __slots__ = ("_data",)

    def __init__(self, values: Iterable[float]) -> None:
        self._data = tuple(float(x) for x in values)

    def __len__(self) -> int:
        return len(self._data)

    def __iter__(self) -> Iterator[float]:
        return iter(self._data)

    @overload
    def __getitem__(self, idx: int) -> float: ...
    @overload
    def __getitem__(self, idx: slice) -> "Vector": ...
    def __getitem__(self, idx: int | slice) -> "float | Vector":
        if isinstance(idx, slice):
            return Vector(self._data[idx])
        return self._data[idx]

    def __repr__(self) -> str:
        return f"Vector({list(self._data)})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        return self._data == other._data

    def __hash__(self) -> int:
        return hash(self._data)

    def _check(self, other: "Vector") -> None:
        if len(self) != len(other):
            raise ValueError("length mismatch")

    def __add__(self, other: "Vector") -> "Vector":
        if not isinstance(other, Vector):
            return NotImplemented
        self._check(other)
        return Vector(a + b for a, b in zip(self, other))

    def __sub__(self, other: "Vector") -> "Vector":
        if not isinstance(other, Vector):
            return NotImplemented
        self._check(other)
        return Vector(a - b for a, b in zip(self, other))

    def __mul__(self, scalar: float) -> "Vector":
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector(a * scalar for a in self)

    def __rmul__(self, scalar: float) -> "Vector":
        return self.__mul__(scalar)

    def __matmul__(self, other: "Vector") -> float:
        if not isinstance(other, Vector):
            return NotImplemented
        self._check(other)
        return sum(a * b for a, b in zip(self, other))

    def __abs__(self) -> float:
        return math.sqrt(self @ self)

    def normalized(self) -> "Vector":
        n = abs(self)
        if n == 0:
            raise ValueError("cannot normalize zero vector")
        return self * (1 / n)
