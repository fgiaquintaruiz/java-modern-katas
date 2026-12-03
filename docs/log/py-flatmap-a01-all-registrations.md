# Exercise log: Python twin A01 all_registrations

Source: [a01_all_registrations.py](../../python/katas/flatmap/a01_all_registrations.py), test: [test_a01_all_registrations.py](../../python/tests/flatmap/test_a01_all_registrations.py), Java original: [A01AllRegistrations.java](../../src/main/java/com/fgiaquinta/katas/streams/flatmap/A01AllRegistrations.java).

Format: first Python exercise, exercise mode. The learner had solved the Java and Kotlin versions; Python syntax was new. Started 2026-11-30, solved 2026-12-03.

Story: Lucía runs night dispatch and builds the insurer's 05:00 list of registrations by copying from each airport's fleet screen by hand.

## Attempts

- Attempt 1: typed `airports.` looking for a stream. A Python list has no `stream()`; this is a language gap, so the basics were given straight: the `for` loop, the list comprehension, and two `for` clauses as the flattening shape, shown on a words-to-letters example.
- Attempt 2, red: `registrations = [by_registration for airport in airports for fleet in airport.fleet]`. Both clauses in the right order. Hint after the second attempt: the front slot can only use names the `for` clauses declare; one item of `airport.fleet` is not a fleet; the list is built but never handed back.
- Tooling detour: IntelliJ auto-added `from python.katas.domain import Aircraft` and a `Fleet` import. The test run failed at collection with `ModuleNotFoundError: No module named 'python'`; the learner read the traceback bottom-up and removed both lines. IntelliJ also had no Python interpreter attached to the module.
- Attempt 3, red: `registrations = [aircraft.registration for airport in airports for aircraft in airport.fleet]` with no `return`. Both tests failed with `assert None == [...]`. A function that ends without `return` hands back `None`, where Java would refuse to compile. Asked what was missing, the learner answered "return it?".
- Attempt 4, green: `return [aircraft.registration for airport in airports for aircraft in airport.fleet]`.

## Internals exchange

- Order of the clauses. Learner: "the first for is the outer for the second one is the inner and the var after the second for is referenced after the return to access the aircrafts registration". Clear.
- Barcelona's empty fleet. Learner: "when the pipeline tries to access the fleet for barcelona but is empty, it goes to the next one". Clear.
- When the list exists. Learner: "the list exists in memory when the return is reached". Unclear: it named the line, not which of building and returning comes first. Re-asked as: has every aircraft been visited when the caller receives the result? Learner: "every aircraft at every airport has been visited". Clear; the term eager was then named.

## Principle question

Question: what is the property of a function that changes nothing it is given and returns the same output for the same input, and what goes wrong for Lucía if the function empties each fleet as it reads?

- First answer: "inmutable? the second time the function is called it will return none". Two unclear spots: immutable describes data, not a function's behaviour; and the second call would not return `None`.
- Second answer: "name funcional interface, an empty list of regitrations making her think there are no registration to report". The consequence is right: a silent, valid-looking wrong answer. The name was a second miss and a vocabulary gap, so it was given: a pure function, no side effects.

## Anchor

Learner: "unpacking line, one big box is opened all smaller boxes are read and write down a piece of paper, empty big boxes are ignored and when no big boxes left the paper is taken to the boss". The paper going to the boss only when no boxes are left is the eager part.

## Cold re-ask

- Pure function versus immutable data.
- Eager list comprehension versus the lazy alternative.
- A function without `return` gives `None`.
