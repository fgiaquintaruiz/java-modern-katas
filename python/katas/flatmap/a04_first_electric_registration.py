"""Exercise A04 (Python twin), First electric registration.

Story: Ingrid plans maintenance. The mobile charging unit has to go to the
first electric aircraft on the inspection round, and she finds it by reading
every fleet list from the top, even long after she has passed it. On the days
there is none she has no answer at all, and the round starts late.

Statement: Given a list of Airport, scan airports and their fleets in order for
the first aircraft whose engine type is ELECTRIC, and return its registration,
or ``None`` when there is none. The scan must stop logically at the first
match; nothing after it needs to be inspected for the result to be correct.

Concepts: ``next(generator, None)`` as the short-circuiting terminal; a
generator expression with nested ``for`` clauses stays lazy, so the aircraft
after the match is never read; ``None`` as the Python stand-in for an empty
Optional; a list comprehension in the same place would read every fleet first.

Internals:
1. In the first test the first aircraft arrives at the comparison and fails,
   so the generator moves on to the second one, which also fails, and then to
   the third one, which passes. ``next`` only pulls one item, the next item
   that passes the comparison in the generator it is given, so that becomes
   the only item it sees, and the fourth aircraft is never compared.
2. ``None`` gets used when none of the aircraft passes the comparison, as in
   the second test: it is the default, and since the iterator is exhausted we
   receive the default value.

Anchor: I go to a copy shop, hand over a document and ask for a print of only
the first page that contains the word matrix; the person gives me back the
copy of that one page, and if nothing is found says "I didn't find anything".

Log: ``docs/log/py-flatmap-a04-first-electric-registration.md``
"""

from katas.domain import Airport, EngineType


def first_electric_registration(airports: list[Airport]) -> str | None:
    return next((aircraft.registration
                 for airport in airports for aircraft in airport.fleet
                 if aircraft.engine == EngineType.ELECTRIC), None)
