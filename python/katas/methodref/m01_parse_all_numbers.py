"""Exercise M01 (Python twin), Parse all numbers.

Story: Aisha is a gate agent. The gate scanner exports seat counts as text and
the boarding sheet needs them as numbers, in the same order. She retypes them
before every flight; yesterday a slip turned 18 seats into 81 and boarding
stopped for a recount.

Statement: Convert each string to an ``int`` and return the results in input
order. Passing the ``int`` class itself as the function value is REQUIRED; a
lambda is not accepted.

Concepts: functions and classes are values, so ``int`` travels into ``map``
the way ``Integer::parseInt`` travels into ``Stream.map``; ``map`` is lazy and
``list`` drains it in input order; ``lambda s: int(s)`` only adds a frame
around the same call, nothing else.

Internals: TODO: fill after solving.

Anchor: TODO: your own image, written by you.
"""


def parse_all(raw: list[str]) -> list[int]:
    raise NotImplementedError("Not solved yet")
