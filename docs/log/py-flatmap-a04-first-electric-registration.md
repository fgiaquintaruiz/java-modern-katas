# Exercise log: Python twin A04 first_electric_registration

Source: [a04_first_electric_registration.py](../../python/katas/flatmap/a04_first_electric_registration.py), test: [test_a04_first_electric_registration.py](../../python/tests/flatmap/test_a04_first_electric_registration.py), Java original: [A04FirstElectricRegistration.java](../../src/main/java/com/fgiaquinta/katas/streams/flatmap/A04FirstElectricRegistration.java).

Format: fourth Python exercise, exercise mode, one session on 2026-12-14.

Story: Ingrid plans maintenance; the mobile charging unit goes to the first electric aircraft on the inspection round, and she finds it by reading every fleet list from the top, even long after she has passed it.

## Attempts

- Cold re-ask at the start, square brackets against parentheses. Learner: "for inside brackets creates a list in parentheses is generator that passes the element down one by one". Clear.
- Tooling: the tests were run from IntelliJ's green arrow for the first time, on the project interpreter.
- First step: `return None`. One test green (no electric aircraft), one red.
- Before the first real attempt the learner had `return if true` and asked: "how do we do an else I didn't try if the expression will return none directly though if none is found". Told straight, as language: the conditional expression puts the value first (`a if condition else b`), the boolean is `True`; a generator expression returns nothing by itself, `next` pulls one element, an exhausted iterator raises `StopIteration`, and a second argument to `next` is handed back instead.
- Attempt 1, red, both tests: `next((aircraft.registration if aircraft.engine.ELECTRIC == EngineType.ELECTRIC else None for airport in airports for aircraft in airport.fleet), None)`. `'EC-AAA' != 'EC-E01'`. The import was the right one this time. The learner was asked what the left side of the `==` evaluates to for a piston aircraft; he corrected the comparison without answering in words. Left open: on an enum member, `.ELECTRIC` reaches the sibling member, so the condition was always true.
- Attempt 2, red, one test: the same line with `aircraft.engine == EngineType.ELECTRIC`. `None != 'EC-E01'`. Asked for the four values the generator hands to `next`. First answer: "false, false, true, true", the results of the comparison and not the values produced. Re-asked. Learner: "none, none, EC-E01, EC-E02?". Clear. Asked which slot drops items. Learner: "I don't know I'm looking at the previous exercise but I missed something". Directed hint: an `if` after the last `for`, with no `else`, is a filter; an `if ... else` in the front slot only chooses between two values.
- Attempt 3, not run: the A03 shape, `next((aircraft.registration for airport in airports if any(aircraft.engine == EngineType.ELECTRIC for aircraft in airport.fleet)), None)`. IntelliJ: "Unresolved reference 'aircraft'". Explained: a name made by a `for` inside a generator exists only inside that generator's parentheses; A03 wanted airports, so `any` over the fleet fitted, and here the wanted item is an aircraft, so the aircraft loop belongs in the outer generator. The learner was sent back to the two `for` clauses of attempt 2 with the condition moved to the end.
- Attempt 4, green: `next((aircraft.registration for airport in airports for aircraft in airport.fleet if aircraft.engine == EngineType.ELECTRIC), None)`. `ruff` and `mypy` clean; the first `ruff` run was from the repo root and failed to start.

## Internals exchange

- Which of the four aircraft are compared. First answer: "it runs on the first electric one and the rest are discarded". Unclear: what happens to the two before it, and compared-and-failed against never looked at. Second answer: "All of 4 of them are compared, but only one is handed to next. The first electric one". The second half is right, the first is a miss. Third answer: "there is no counter to say give me only the first electric registration ... The only thing that I'm seeing is that the next stops when the iterator is exhausted. So not really sure what happens there". Explained after the third try: `next` is one pull and not a loop; the generator pauses after handing over EC-E01 and is never woken again, so EC-E02 is never compared; three comparisons.
- The learner had opened the docstring of `next` in the editor: "then I fall for the wrong Java doc, I guess, or doc string". The docstring was read again together: "Return the next item" is one item; the sentence about an exhausted iterator describes asking when nothing is left, not running until the end.
- Said back. Learner: "for the first aircraft. It arrives to the comparison, but it fails. So the generator moves on to the second one, which also fails. Then moves to the third one, which passes. And since we are using next, which only pulls one item ... it becomes the only item that it sees. So the fourth aircraft is never compared, and none gets used when none of the aircraft passes the comparison in the second test. the none is the default, and since the iterator is exhausted, we receive the default value". Clear.

## Principle question

Question: `next` knows nothing about airports, fleets or the filter; it only asks one object for one more element, and that object walks the nested levels and remembers where it stopped. Which design pattern is that, and what would the caller have to know without it?

- First answer: "Might be strategy or command". Both are misses; what each of those two is about was stated, and a nudge given: the name is a word the learner had used himself in the last minutes.
- Second answer: "iterable Better said, iterator". Clear; the difference between the two words was added.
- Second half. Learner: "lists that they are lists". Clear: the caller would have to know both levels are lists and keep its own position in each.

## Anchor

Learner: "I go to copy store and I send him a document and I ask him to print only the first page that contains the word matrix. So the person ... should only return to me or print the copy of that page containing the matrix. And if the person does not found anything, it's gonna say, hey, I didn't find anything". The image has the single request, the first match and the fallback; it does not say that the pages after the match are never read.

## Cold re-ask

- `next` is one pull, not a loop; `StopIteration` and the default.
- A conditional expression in the front slot chooses a value; an `if` after the last `for` drops the item. Third exercise in a row on the slots.
- Why `aircraft.engine.ELECTRIC == EngineType.ELECTRIC` was true for a piston aircraft.
- A name made by a `for` inside a generator lives only inside that generator.
- Iterator against iterable; Strategy and Command in one sentence each.
