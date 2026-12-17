"""Exercise A07 (Python twin), Large aircraft with a push-style generator.

Story: Aisha is a gate agent. A group booking grew overnight and she needs
every aircraft, across all airports, with at least a given number of seats. She
checks airport by airport on a slow terminal while the group stands at the
gate, and the departure slot is about to slip.

Statement: Given a list of Airport and a minimum seat count, return every
aircraft across all airports whose ``seats`` is greater than or equal to
``min_seats``. Java solves this with ``mapMulti``; the Python twin MUST be built
on a generator function that ``yield``s each matching aircraft downstream, with
``list(...)`` as the only collection built. A nested comprehension that
materialises an inner list per airport is NOT accepted, even though it
produces the same result.

Concepts: ``yield`` as the Python shape of ``mapMulti``, the function pushes
elements to the consumer instead of returning an inner collection; no
per-airport allocation, the generator frame is the only state; compare with
``itertools.chain.from_iterable`` plus ``filter``, which also stays lazy but
builds the pipeline from two generic pieces instead of one explicit loop.

Internals: The helper body starts running when the ``list`` call asks it for a
value. ``yield`` is a lazy mechanism: it hands out a value only when ``list``
asks, and in the meantime the helper saves its position. ``list`` receives each
aircraft, and that list is the only collection built.

Anchor: A warehouse worker: I ask him to hand me the first box and tell him the
box needs to be of a specific size or colour, and he brings it back. I
represent the list, the worker represents the yield, and he hands me the box.
He remembers exactly which part of the aisle and shelf he took that box from.
The boxes pile up in my truck, which represents the list.

Log: ``docs/log/py-flatmap-a07-large-aircraft-with-map-multi.md``
"""
from collections.abc import Iterator

from katas.domain import Aircraft, Airport


def large_aircraft(airports: list[Airport], min_seats: int) -> list[Aircraft]:
    return list(_get_bigger_aircrafts(airports, min_seats))

def _get_bigger_aircrafts(airports: list[Airport], min_seats: int) -> Iterator[Aircraft]:
    for airport in airports:
        for aircraft in airport.fleet:
            if aircraft.seats >= min_seats:
                yield aircraft
