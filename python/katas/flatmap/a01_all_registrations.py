"""Exercise A01 (Python twin), All registrations.

Story: Lucía runs night dispatch. At 05:00 the insurer wants one list of every
registration parked across all airports, and today she builds it by opening
each airport's fleet screen and copying by hand. Last week she missed two
aircraft and a departure was held on the ground.

Statement: Given a list of Airport, flatten the fleets of all airports into a
single list of registrations. This is the canonical one-to-many flattening
exercise: airports map to fleets, and fleets map to registrations.

Concepts: a comprehension with two ``for`` clauses as one-to-many flattening;
``itertools.chain.from_iterable`` as the lazy alternative; a list comprehension
is eager and allocates the whole result, a generator expression hands out one
element at a time; encounter order survives flattening.

Internals:
1. The first ``for`` is the outer loop and the second one is the inner loop;
   the variable declared by the second ``for`` is the one referenced right
   after ``return`` to access the aircraft's registration.
2. When the pipeline tries to access the fleet for Barcelona and finds it
   empty, it goes on to the next airport.
3. Every aircraft at every airport has been visited before the list is
   returned.

Anchor: An unpacking line: one big box is opened, all the smaller boxes inside
are read and written down on a piece of paper, empty big boxes are ignored, and
when no big boxes are left the paper is taken to the boss.

Log: ``docs/log/py-flatmap-a01-all-registrations.md``
"""

from katas.domain import Airport


def all_registrations(airports: list[Airport]) -> list[str]:
    return [aircraft.registration for airport in airports for aircraft in airport.fleet]
