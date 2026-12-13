# Exercise stub: replace each `raise NotImplementedError` with your implementation.
# Run: uv run pytest tests/test_ex11_dunders.py -v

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
        raise NotImplementedError("TODO: implement me")

    def __len__(self) -> int:
        raise NotImplementedError("TODO: implement me")

    def __iter__(self) -> Iterator[float]:
        raise NotImplementedError("TODO: implement me")

    @overload
    def __getitem__(self, idx: int) -> float: ...

    @overload
    def __getitem__(self, idx: slice) -> "Vector": ...

    def __getitem__(self, idx: int | slice) -> "float | Vector":
        raise NotImplementedError("TODO: implement me")

    def __repr__(self) -> str:
        raise NotImplementedError("TODO: implement me")

    def __eq__(self, other: object) -> bool:
        raise NotImplementedError("TODO: implement me")

    def __hash__(self) -> int:
        raise NotImplementedError("TODO: implement me")

    def _check(self, other: "Vector") -> None:
        raise NotImplementedError("TODO: implement me")

    def __add__(self, other: "Vector") -> "Vector":
        raise NotImplementedError("TODO: implement me")

    def __sub__(self, other: "Vector") -> "Vector":
        raise NotImplementedError("TODO: implement me")

    def __mul__(self, scalar: float) -> "Vector":
        raise NotImplementedError("TODO: implement me")

    def __rmul__(self, scalar: float) -> "Vector":
        raise NotImplementedError("TODO: implement me")

    def __matmul__(self, other: "Vector") -> float:
        raise NotImplementedError("TODO: implement me")

    def __abs__(self) -> float:
        raise NotImplementedError("TODO: implement me")

    def normalized(self) -> "Vector":
        raise NotImplementedError("TODO: implement me")
