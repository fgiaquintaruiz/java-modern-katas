# Exercise log: Python twin A06 upgrade_candidates

Source: [a06_upgrade_candidates.py](../../python/katas/flatmap/a06_upgrade_candidates.py), test: [test_a06_upgrade_candidates.py](../../python/tests/flatmap/test_a06_upgrade_candidates.py), Java original: [A06UpgradeCandidates.java](../../src/main/java/com/fgiaquinta/katas/streams/flatmap/A06UpgradeCandidates.java).

Format: sixth Python exercise, exercise mode, one session on 2026-12-16.

Story: Tomás leads customer care; when a customer asks for something better than the aircraft they chartered he checks the departure airport's fleet by eye, misses options, and upgrades that could have been sold go unsold.

## Attempts

- Cold re-ask at the start, the name of the pattern behind the empty list of extras in A05. Not answered: the learner went straight to the code. Carried over.
- Attempt 1, red, both tests: `[Upgrade(charter.id, charter.aircraft.registration) for charter in charters for aircraft in charter.origin.fleet if charter.aircraft.category > aircraft.category]`. The two `for` clauses and the filter slot were right. The learner was asked to open the difference and compare the first `Upgrade` produced with the first expected one.
- Attempt 2, green: `[Upgrade(charter.id, aircraft.registration) for charter in charters for aircraft in charter.origin.fleet if aircraft.category > charter.aircraft.category]`. Learner: "Realized that I was passing the wrong registration. I should have passed the fleet registration, not the one that it was in the charter list parameter". He also turned the comparison around and did not mention it. No hint was needed.

## Internals exchange

- Asked to walk R2, the charter of the wide body, through the five aircraft of the fleet. Learner: "The first aircraft is gonna have category regional. So I don't remember what it's called again, drop state. Then we're gonna have the white body, which is not better than what we already have, so it drops it again. And then we have the next one, which is the cargo, and if returns a true there ... the charter.aircraft.category comes from the charters that the user asked to check, and the aircraft.category, the first part that compares in the if, comes from the origin fleet. So yeah, the upgrade is going to be built only when we get to the cargo category". The two sides and the strict comparison are right. Missing: the narrow body is also compared and dropped, and the business jet is compared after the cargo and passes, so R2 builds two upgrades.
- Asked what `>` compares between two enum members. Learner: "the enums in Python have an internal number assigned in the order that they are defined or written in the code. So that's what we are comparing". Half right: the values are 1 to 5 in declaration order, but a plain `Enum` does not support `>`; `EngineType.ELECTRIC > EngineType.PISTON` raises `TypeError`. Asked what `AircraftCategory` has that `EngineType` lacks, with both classes shown. Learner: "You have the total ordering annotation and LT definition. I guess that's an internal method, which basically compares the self value less than other value". Clear. Told as vocabulary: special (dunder) method, and decorator, not annotation.
- Asked where `>` comes from when only `<` is written. Learner: "it's kind of implicit, right? If because it's the self value is not less than the other value, then it's greater, right?". Two corrections, told straight: it is not implicit, `@total_ordering` writes `>`, `<=` and `>=` from `__lt__` plus equality; and "not less than" alone would make the wide body greater than itself, the generated `>` is "not less than and not equal".
- Dictated for the docstring. The last sentence of the second point ("Only when the left one is greater is an `Upgrade` built") was added by the assistant from the learner's earlier walk and flagged to him.

## Principle question

Question: the test builds brand-new `Upgrade("R1", "EC-NAR")` objects and `==` says they are equal to the ones the line built, although they are different objects in memory. What is the pattern name for an object defined only by the values it holds, and what in the `Upgrade` class gives it that behaviour?

- First answer: "that would be the identity, right? ... the equal is going to look at every field of the object and it's going to compare it against the other object. So if all the fields are equal, then both objects are equal, even if the instance of the object or the copy of the object is actually different". The mechanism is right; the word is reversed (identity is being the same object in memory, what he described is equality by value); no pattern name and nothing about the class.
- Second answer: "I have no idea on the name. And what nobody wrote an equals method. Also, I don't know how it works in Python". Both told straight, as vocabulary and language: Value Object; `@dataclass` writes `__init__`, `__repr__` and `__eq__` field by field, and `frozen=True` forbids reassignment and adds the hash; the twin of a Java record.

## Anchor

The learner could not think of an image and asked for three options. He was given three bare settings (a hotel desk, a phone shop, a football coach and the bench) and asked to do the mapping himself. Learner: "I'm gonna go with the football coach ... we're gonna receive the players in the pitch, which is the assigned aircraft or charter, and then we're gonna look for others that are better than that, and if they are better, they're going to the list, otherwise discarded". The image has the comparison and the filter; it does not say that the search is repeated for every player on the pitch, nor where the others are looked for.

## Cold re-ask

- Null object, from memory (still open from A05).
- Value Object, and identity against equality.
- What `@dataclass(frozen=True)` writes for you.
- Why `>` works on `AircraftCategory` and not on `EngineType`; what `@total_ordering` adds; why the generated `>` needs "and not equal".
- Decorator against annotation.
