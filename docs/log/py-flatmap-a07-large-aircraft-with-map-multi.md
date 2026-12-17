# Exercise log: Python twin A07 large_aircraft

Source: [a07_large_aircraft_with_map_multi.py](../../python/katas/flatmap/a07_large_aircraft_with_map_multi.py), test: [test_a07_large_aircraft_with_map_multi.py](../../python/tests/flatmap/test_a07_large_aircraft_with_map_multi.py), Java original: [A07LargeAircraftWithMapMulti.java](../../src/main/java/com/fgiaquinta/katas/streams/flatmap/A07LargeAircraftWithMapMulti.java).

Format: seventh Python exercise and the last of block A, exercise mode, one session on 2026-12-17.

Story: Aisha is a gate agent; a group booking grew overnight and she checks airport by airport on a slow terminal for aircraft with enough seats while the departure slot is about to slip.

## Attempts

- Cold re-ask at the start, the pattern behind the empty list of extras in A05. First answer: "iterator", the A04 pattern. Second answer: "nullable", half the name. Told: Null object, and how it differs from a nullable type, where the caller still checks.
- `yield` was introduced straight in the statement, as new syntax: a function whose body contains `yield` is a generator function, calling it does not run the body, each `yield` hands out a value and pauses.
- First step: `return list()`. Learner: "not really sure how to use yield though". Told, as language: `yield` is a statement like `return`, it lives in the body of a function inside ordinary loop statements, so the solution has two pieces, a function that yields and `large_aircraft` passing a call to it into `list(...)`. A neutral example was shown (`doubled`, one loop, no filter).
- The learner asked whether putting the helper below the public function, as in Java, is good practice in Python. Answered: it works, because names are looked up when the function is called; the style guide prescribes no order; a leading underscore is the convention for "internal". The earlier "above or inside" was too narrow.
- Attempt 1, green: a helper `_get_bigger_plains(airports, min_seats)` with two `for` statements, an `if aircraft.seats >= min_seats:` and `yield aircraft`, called as `list(_get_bigger_plains(airports, min_seats))`. No hint on the logic was needed.
- Tools: `mypy` reported the missing return type on the helper and `ruff` a missing newline at the end of the file. The annotation was told (`Iterator[Aircraft]` from `collections.abc`); the learner first wrote `-> Aircraft`, IntelliJ flagged it, and it was told again. The helper was renamed to `_get_bigger_aircrafts`.
- Tooling: `mypy` typed bare in the terminal was not found; the tools run as `uv run mypy` and `uv run ruff check --fix` from `python/`. The learner installed the Mypy plugin (szabope) in IntelliJ; the Ruff plugin is not offered for his build.

## Internals exchange

- Asked when the helper's body starts running and what happens between handing out EC-BBB and comparing EC-CCC. Learner: "the yield is basically a lazy way of working ... As soon as the list in the main method body asks for the helper to run ... the ECBBB is gonna go into the state of the yield, and then we're gonna compare ECCCC". Lazy and the start are right. Unclear: where EC-BBB goes and what the helper does meanwhile.
- Re-asked: who receives EC-BBB, and what the helper does until the next value is asked for. Learner: "the only one that I see could be the iterable aircraft function returning. So the helper keeps the state until the whole helper finishes ... it's not an allocation, it's just the state's like temporary state, like in Java stream ... Nothing. It's lazy, so it's not gonna do anything until the next value is asked for". The kept state and the waiting are right; the receiver is not named. Directed hint after the second try: look for who is asking; one call in `large_aircraft` pulls the values out.
- Learner: "The list call. The to list in Java. Well, yeah, I thought it was that one, but for some reason I thought it was gonna be earlier ... probably there we have the state or an allocation of the appending values until the generator is exhausted". Clear.
- The learner asked how the position survives "while nothing is moving". Explained: every running function has a frame with its locals and an instruction marker; Python frames live on the heap, the generator object keeps its frame alive, `yield` saves the marker and the next ask resumes it; the compiler only flags the function as a generator. Shown on his own generator: after the first ask the frame was paused at the `yield` line with `airport = MAD` and `aircraft = EC-BBB`; after the second it held `airport = BCN`; once exhausted the frame was gone.

## Principle question

Question: the helper never mentions a list. If tomorrow only the first big-enough aircraft is needed, or only a yes or no, what would you change in the helper, and which SOLID letter describes that situation?

- First answer: "open for extension, closed for modification. So I could probably create a new helper calling this one. But yeah, not really sure". The letter is right and so is the idea that the helper stays untouched. Unclear: what the new caller would use.
- Asked what would replace `list` in each case. Learner: "yes or no? I'm pretty sure this is the any function, but on the first big enough ... we need an if statement. But I don't know ... Let me check A03 and A04. Okay, I already check and I have the next function". `any` from memory, `next` after looking it up; no `if` is needed in the caller because the helper already filters.

## Anchor

The learner asked again for three settings (a book with a bookmark, a warehouse worker, a paused series) and did the mapping himself. Learner: "the warehouse worker ... I ask ... to hand me the first box. Then I'm telling it actually that the box needs to be of a specific size or color or something. And he brings it back. Basically, I represent the list. The worker represents the yield ... you remember exactly in which part of the aisle and shelf took that box from ... I have the boxes in my truck, which represent the list. So the boxes pile up in the truck". The image has the asking, the filter, the remembered place and the single pile. Two loose ends: the worker stands for the whole helper, and `yield` is the moment he hands the box over; "I" and the truck are both given the role of the list, the one asking and the one collecting.

## Cold re-ask

- Null object, from memory (missed twice now).
- What calling a generator function does, and when its body starts.
- Where a paused generator keeps its place (the frame), and why a Java method cannot do the same.
- `Iterator[Aircraft]` as the return type of a generator function.
- `next` with a default, without looking it up.
- Not asked today: Value Object and identity against equality; why `>` fails on `EngineType`.
