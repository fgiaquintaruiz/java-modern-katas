# Exercise log: Python twin A02 distinct_features_sorted

Source: [a02_distinct_features_sorted.py](../../python/katas/flatmap/a02_distinct_features_sorted.py), test: [test_a02_distinct_features_sorted.py](../../python/tests/flatmap/test_a02_distinct_features_sorted.py), Java original: [A02DistinctFeaturesSorted.java](../../src/main/java/com/fgiaquinta/katas/streams/flatmap/A02DistinctFeaturesSorted.java).

Format: second Python exercise, exercise mode, one session on 2026-12-10. First session under the Python-only plan.

Story: Tomás leads customer care and reads features from a hand-typed list with repeats and no order; he promised a feature no aircraft has and the customer cancelled.

## Attempts

- Before the first run: the learner asked whether Python uses camel case or snake case. Told straight: snake case for functions, variables and files, capitalised words for classes, capitals for constants.
- Before the first run: with three `for` clauses half written, the learner believed a third level of flattening was not allowed, because autocomplete after `aircaft.` offered templates and no fields. Corrected: clauses chain as deep as the data goes; the field name is in `domain.py`.
- Tooling detour: IntelliJ could not run the test ("Please select a module with a valid Python SDK"), the same missing interpreter as in A01. The command line was used. The first run was from the repo root, so it used the global Python 3.12 and not the project's 3.15; pointed out, left for later.
- Collection error: `ModuleNotFoundError: No module named 'python'` from an auto-added `from python.katas.domain import Airport` on line 25, the same error as in A01. The learner asked where the traceback was; its last three lines were shown and read bottom-up. Learner: "the issue is an import for the airport, but is using the Python package. So I removed it".
- Attempt 1, red: three `for` clauses returning the flattened list. `At index 0 diff: 'WIFI' != 'CATERING'` and `Left contains 2 more items`. The learner was asked which missing step each line points to and sent to the Concepts section.
- Attempt 2, green, no hint: `return sorted(set([distinct_features for airport in airports for aircaft in airport.fleet for distinct_features in aircaft.features]))`. The learner was unsure whether the brackets go inside or outside `set(...)`; explained as inside-out evaluation of ordinary function calls. The word docstring was given.

## Internals exchange

- Containers. Learner: "we have the first list from the brackets, then the set, and then the sorted, probably 3". Clear.
- How `set` finds a repeat. Learner: "No idea how it works in Python, but in Java you have ... The hash code ... And then if the hash code is the same, it uses the equals to check". Clear; the Python names `__hash__` and `__eq__` were given.
- `sorted`. In: "A hash set probably of type string". Out: "No idea on that one". Re-asked through the function signature and the passing test. Learner: "the sorter handles back a list of strings". Clear. On the barrier: "Usually you need to have all the elements in sorted". Clear.
- Lazy or eager, cold re-ask from A01. The learner was not sure which one Python is by default, then judged the A01 description to be eager, and explained the confusion: "usually the lazy behavior happens right before returning the result in Java for the toList collector". The Java split between lazy middle steps and the terminal trigger was contrasted with a comprehension that runs at the brackets. On the other two steps: "the set will start the work as soon as it gets the list from the brackets ... And the same for the sorted". Clear.

## Principle question

Question: if the returned list is passed through `set` and `sorted` again, what changes, and what is the name for an operation where doing it twice gives the same as doing it once?

- First answer: "return the same result, and the name is a pure function, I think". The behaviour is right; the name is a miss. The difference was drawn with "add one", which is pure but changes when its output is fed back in, and a pointer to PUT versus POST.
- Second answer: "I know it's not recursive. I think I have it in the tip of my tongue, but yeah, I don't remember". A vocabulary gap after two tries, so it was given: idempotent.

## Anchor

The learner started with a Russian doll, found the hole himself ("the first doll, that it's airports, can have more than one doll"), and switched to boxes: "one big box, which is the airport with the aircraft, and inside the aircraft box you have the feature, the buttons ... in the desk you're gonna lay out all the buttons, and if there is more than one button that matches, you leave it out of that desk ... Once you open all the boxes, you're gonna move the buttons for the dedupe desk to the sorting desk". In the image the repeats are dropped as the buttons arrive; in the code every button is first collected in a list and the repeats are dropped in a second step.

## Cold re-ask

- Idempotent versus pure function.
- Eager comprehension versus lazy Java stream steps; second time on the list.
- `sorted` always returns a new list.
- `__hash__` and `__eq__` as the Python names.
- Reading a traceback bottom-up; second time the `python.` import appeared.
