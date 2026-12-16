"""Exercise A06 (Python twin), Upgrade candidates.

Story: Tomás leads customer care. When a customer asks for something better
than the aircraft they chartered, he checks the departure airport's fleet by
eye for anything of a higher category. He misses options, and upgrades that
were there to be sold go unsold.

Statement: Given a list of Charter, for each charter consider every aircraft in
the origin airport's fleet and collect those whose AircraftCategory tier is
strictly higher than the tier of the aircraft actually chartered, wrapped as
Upgrade. Tier is the enum's declaration order (e.g. WIDE_BODY ranks above
NARROW_BODY).

Concepts: a nested comprehension whose ``if`` clause closes over the outer
``charter``; ``>`` between AircraftCategory members follows declaration order
(the twin of Java's enum ``compareTo``); cartesian-style expansion of one
charter against a whole fleet; a frozen dataclass as the twin of a record,
with equality by value.

Internals:
1. The outer loop is the charters we receive, and the inner loop is the list
   of aircraft available in the origin airport. We cross-reference them to
   get the list of possible upgrade candidates.
2. The ``if`` compares the category of an aircraft in the origin airport's
   fleet with the category of the aircraft the passenger has assigned: the
   left side comes from the origin fleet list, the right side from the
   passenger's charter. Only when the left one is greater is an ``Upgrade``
   built.
3. ``>`` works between two categories because the enum has a special method
   and a decorator: the special method provides the less-than implementation
   and the decorator provides the rest. Together they are the same as a
   ``compareTo`` method, or ``Comparable``, in Java or Kotlin.

Anchor: A football coach: we receive the players on the pitch, which are the
assigned aircraft of each charter, and then we look for others that are better
than that one; if they are better they go on the list, otherwise they are
discarded.

Log: ``docs/log/py-flatmap-a06-upgrade-candidates.md``
"""

from dataclasses import dataclass

from katas.domain import Charter


@dataclass(frozen=True)
class Upgrade:
    """A candidate upgrade: the charter that could be upgraded, and the
    registration of the origin-airport aircraft offered as the upgrade.

    charter_id: id of the charter being considered for an upgrade
    registration: registration of the candidate aircraft in the origin fleet
    """

    charter_id: str
    registration: str


def upgrade_candidates(charters: list[Charter]) -> list[Upgrade]:
    return [Upgrade(charter.id, aircraft.registration)
            for charter in charters
            for aircraft in charter.origin.fleet
            if aircraft.category > charter.aircraft.category]
