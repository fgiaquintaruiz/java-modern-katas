"""Exercise A03 (Python twin), Cities offering a category.

Story: Tomás leads customer care. A customer on the phone wants a given
category of aircraft and asks which cities can supply one. Tomás scrolls
through every airport's fleet while the customer holds, and a city with two
airports comes up twice. Calls drag on and some customers hang up.

Statement: Given a list of Airport and an AircraftCategory, return the set of
city names of airports that have at least one aircraft of that category in their
fleet. Two airports sharing the same city collapse into a single entry, since
city identity is what matters here, not airport identity.

Concepts: ``any`` over a generator expression on the inner fleet as a
short-circuiting predicate, it stops at the first aircraft that matches; a set
comprehension collapses duplicate cities through hash and equality; no
flattening here, because the city lives on the airport, not on the aircraft.

Internals:
1. ``any`` with the generator iterates over the aircraft and, as soon as it
   finds one with the matching category, it stops and returns control to the
   outer loop. Each item it receives is a boolean, one per aircraft, made only
   when ``any`` asks for it; with square brackets the whole list of booleans
   would be created first and then handed to ``any``.
2. The curly braces build the set directly, with no list in between.
3. When the second Madrid arrives at the set, it does the hash code and, since
   a value is already there, also the equals, and it rejects the second Madrid.

Anchor: Open the big airport box and look into the aircraft boxes for the
category; the person looking stops as soon as the first matching one is found,
and the city on the airport box is written down on a table. With the next
airport the loop starts again, and the person at the table compares the Madrid
on the box with the Madrid on the table and does not add another, so the table
stays with one Madrid.

Log: ``docs/log/py-flatmap-a03-cities-offering-category.md``
"""
from katas.domain import AircraftCategory, Airport


def cities_offering(airports: list[Airport], category: AircraftCategory) -> set[str]:
    return {airport.city for airport in airports
                if any(aircraft.category == category for aircraft in airport.fleet)}

