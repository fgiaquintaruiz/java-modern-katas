"""Exercise A02 (Python twin), Distinct features sorted.

Story: Tomás leads customer care. Customers keep asking which onboard features
the fleet offers, and the list he reads from was typed by hand two years ago,
with repeats and in no order. Yesterday he promised a feature that no aircraft
has, and the customer cancelled.

Statement: Given a list of Airport, collect the distinct feature tags of every
aircraft across all airports, sorted alphabetically. Two levels of nesting must
be flattened: airports into aircraft, and aircraft into feature tags.

Concepts: three ``for`` clauses in one comprehension (airports to aircraft to
features); ``set`` as the deduplication step, hashing each tag once; ``sorted``
as a full barrier that must see every element before it emits the first one;
``sorted(set(...))`` versus ``sorted(dict.fromkeys(...))`` when insertion order
has to survive the deduplication.

Internals:
1. Three containers exist by the time the function returns: the brackets create
   the first list, then ``set`` creates the second, then ``sorted`` the third.
   Each one starts its work as soon as it receives the result of the one before.
2. ``set`` finds a repeat as Java does: the hash code first, and if the hash
   code is the same it uses equals to check.
3. A set of strings goes into ``sorted`` and a list of strings comes out.
   ``sorted`` needs all the elements before it starts: only when ``set`` has
   removed the duplicates and passed the set on does the sorting begin.

Anchor: Boxes inside boxes: the big box is the airport, inside it are the
aircraft boxes, and inside each aircraft box are buttons, one per feature; the
buttons are laid out on a desk where a button that matches one already there is
left out, and once all the boxes are open the buttons move from the dedupe desk
to a second desk where they are put in order.

Log: ``docs/log/py-flatmap-a02-distinct-features-sorted.md``
"""

from katas.domain import Airport


def distinct_features_sorted(airports: list[Airport]) -> list[str]:
    return sorted(set([distinct_features for airport in airports for aircaft in airport.fleet
                       for distinct_features in aircaft.features]))
