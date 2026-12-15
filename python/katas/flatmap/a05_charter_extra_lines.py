"""Exercise A05 (Python twin), Charter extra lines.

Story: Henrik is the finance controller. An invoice must show one line for each
extra on each charter, and today he retypes them from the booking screen. Last
month a catering line was left out, the invoice went out wrong and the customer
disputed the whole bill.

Statement: Given a list of Charter, produce one formatted line per extra
attached to each charter, using the format ``"<charterId>:<extraName>"``. A
charter with no extras contributes no lines at all.

Concepts: a nested ``for`` clause over an empty list runs zero times, so the
charter contributes nothing without a filter; the inner clause reads the outer
loop variable ``charter`` (the comprehension scope keeps it alive per
iteration); an f-string for the line; why ``map`` plus ``filter`` cannot
express a one-to-many expansion.

Internals: We iterate over the charters, then over the extras of each one. R1
has two extras, so each one is populated into the f-string and appended to the
list being built. R2 has an empty list in ``extras``, so we get as far as
``for extra in charter.extras``; since it is empty, the ``for`` has nothing to
hand over to ``extra``, the step stops there, and it continues with R3, which
does the same as R1.

Anchor: A person opens a big box that holds several small boxes. They take the
ID label of the big box and write it down on a piece of paper, then open a
small box and look for the extra; if they find one they write its name next to
the ID of the big box, and if they find nothing they write nothing down. Once
all the small boxes are written down, they continue with the next big box.

Log: ``docs/log/py-flatmap-a05-charter-extra-lines.md``
"""

from katas.domain import Charter


def extra_lines(charters: list[Charter]) -> list[str]:
    return [f"{charter.id}:{extra.name}" for charter in charters for extra in charter.extras]
