# Exercise log: Python twin A05 charter_extra_lines

Source: [a05_charter_extra_lines.py](../../python/katas/flatmap/a05_charter_extra_lines.py), test: [test_a05_charter_extra_lines.py](../../python/tests/flatmap/test_a05_charter_extra_lines.py), Java original: [A05CharterExtraLines.java](../../src/main/java/com/fgiaquinta/katas/streams/flatmap/A05CharterExtraLines.java).

Format: fifth Python exercise, exercise mode, one session on 2026-12-15.

Story: Henrik, the finance controller, retypes one invoice line per extra from the booking screen; last month a catering line was left out and the customer disputed the whole bill.

## Attempts

- Cold re-ask at the start, an `if ... else` in the front slot against an `if` after the last `for`. Learner: "the if in the front is actually a condition, and then I mean both are comparisons, but the second one, that the written after the last four, it acts as a filter, not a regular if comparison only". The filter half is clear; what the front one does to the result was not said. Re-asked as: four aircraft in, how many items out with the `if ... else` in front. Learner: "4 items". Clear.
- Before the first attempt the learner asked what "an f-string for the line" in the docstring means. Told straight, as language: an `f` before the opening quote, and anything inside curly braces is evaluated and pasted in; the same idea as a Kotlin string template.
- Attempt 1, not run: `[f"{charter.id extra.name}" for charter in charters for extra in charter.extras]`. IntelliJ: "Unexpected expression part". Told straight, as syntax: one expression per pair of braces, and anything literal, such as a separator, goes outside the braces. The two `for` clauses and their order were right from the start.
- Attempt 2, green: `[f"{charter.id}:{extra.name}" for charter in charters for extra in charter.extras]`. Both tests pass.

## Internals exchange

- Asked to walk R1, R2 and R3 through the line. Learner: "we are iterating over the charter first for R1. Then for each charter ... we are iterating over the extras, which we have two. We have catering. So for that one, we are populating the F string with the two things, the charter ID and the extra name. And we are adding that to the list. Not sure about that ... for R2 ... You're not iterating over null lists. We go to the for extra, the charter.extra, and when the for realizes that it's null, it stops there. It doesn't set the extra variable or anything. So the f string does nothing. It is never run. And then we move on to ... the R3 charter". The walk is right, including the part he doubted (each result is appended to the list being built). Unclear: the word "null".
- Asked what `r2.extras` actually holds and whether the line would behave the same with `None`. Learner: "I guess the asterisk or the star is means the optional field ... the null word came from the Java knowledge unconsciously ... it should work the same way with the none, right?". Two misses, both language, so both told straight: `*extras` in the test helper is varargs, like `Extra... extras` in Java, and with nothing passed the charter stores an empty list; a `for` over `[]` runs zero times, a `for` over `None` raises `TypeError: 'NoneType' object is not iterable`. The line needs no filter only because the domain always provides a list.
- Dictated for the docstring with the corrected wording. Learner: "R2 has an empty list in the extras, so we got until the point of in extra charter.extras. Since it is empty, the for has nothing to hand over to the extra, so the step stops there and continues with the R3, which does the same as R1". Clear.

## Principle question

Question: a charter without extras carries an empty list rather than `None`, so the calling code never needs a special case. Which design pattern is that idea an instance of?

- First reply: "I'm searching with instance of in the cheat sheet but I only get singleton". Not an attempt: the words "instance of" in the question were read as a term to search for. The question was reworded and the learner pointed to the one-sentence column of the Patterns sheet.
- Answer: "null object". Clear, found in the cheat sheet and not from memory.

## Anchor

Learner: "a person opening a package or a box with multiple boxes ... it takes the ID label of the big box, writes it down in a piece of paper, and then opens a small box and looks for the extra, and if it finds an extra, writes the name down next to the charter ID of the big box, and if it finds nothing, it writes nothing down, and then once all the small boxes are written down in the paper, it continues with the next big box". The image has the two levels and the order. In the code a line is only written once an extra is in hand, so a big box with no small boxes leaves no trace on the paper, not even its ID; the image writes the ID first.

## Cold re-ask

- One expression per pair of braces in an f-string; literal text goes outside.
- `*extras` in a signature is varargs, not an optional field.
- A `for` over an empty list runs zero times; over `None` it raises `TypeError`.
- Null object, from memory this time.
- Not asked today: why `map` plus `filter` cannot express a one-to-many expansion; `next` as one pull; why `aircraft.engine.ELECTRIC == EngineType.ELECTRIC` was true for a piston aircraft.
