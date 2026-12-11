# Exercise log: Python twin A03 cities_offering

Source: [a03_cities_offering_category.py](../../python/katas/flatmap/a03_cities_offering_category.py), test: [test_a03_cities_offering_category.py](../../python/tests/flatmap/test_a03_cities_offering_category.py), Java original: [A03CitiesOfferingCategory.java](../../src/main/java/com/fgiaquinta/katas/streams/flatmap/A03CitiesOfferingCategory.java).

Format: third Python exercise, exercise mode, one session on 2026-12-11.

Story: Tomás leads customer care; a customer on the phone wants a category of aircraft and asks which cities can supply one, and a city with two airports comes up twice while the customer holds.

## Attempts

- Before the first run: the learner remembered the Java version and had `set([cities_with_category for airport in airports])`. Learner: "Maybe I can do for cities in airports dot cities. I don't know". Told straight, as language shape: a comprehension has three slots, the expression at the front (Java's `map`), the `for` clause, and an optional `if` at the end (Java's `filter`); each airport has one city, on the airport itself. The learner was pointed to the Concepts section for the counterpart of `anyMatch`.
- Attempt 1, not run: `set([airport.city for airport in airports if any(aircraft.category eq category for aircraft in airport.fleet)])`. The shape was right with no hint. Two things were told straight: `eq` is not Python, equality is `==`; and IntelliJ had added three unwanted imports while typing (`from unicodedata import category`, `from tests.testdata import airport`, `Aircraft`).
- Attempt 2, green: the same line with `==` and the imports removed. `ruff check --fix` fixed one finding, `mypy` was clean. All commands were run from `python/` this time.
- After the internals exchange the learner changed `set([...])` to a set comprehension in curly braces; still green.

## Internals exchange

- Why `any`. Learner: "since usually the any match or any kind of method returns a boolean, I thought it was gonna help us figure out the if condition ... And then I saw that the any takes an iterable, so I thought the for loop was gonna be good in there". On stopping: "We should stop as soon as we find the first match". Clear.
- The bracket-less `for`. The learner did not name it; the name generator expression was given, with "it hands out one value each time someone asks for the next one". The learner asked for that sentence to go into the cheat sheet.
- With square brackets inside `any`. Learner: "the square brackets is gonna create a list first, and then it's gonna hand it to the any method". Clear. On what the list holds, first answer: "a list with all the aircraft that match the category in the param". A miss: the comparison sits in the front slot, not in an `if`. Re-asked with a fleet of three. Learner: "we're creating a Boolean type since we have the comparison. So we're gonna have false, true, and false ... basically a list of Booleans". Clear. The count (ten comparisons against one) was then stated by the assistant.
- The outer brackets. Learner: "a list is created obviously, and the way to write it to remove that step is removing the brackets". Clear. The set comprehension form was given as language.
- Duplicate cities. Learner: "when the second Madrid arrives to the set is going to do a hash code. And since we had values populated, also the equals, and it's going to reject the second Madrid". Clear.

## Principle question

Question: the function reaches through the airport into its fleet and into each aircraft's category; if the fleet becomes a dictionary the function breaks although it only wanted a yes or no. Which principle is that, and where would the yes-or-no question live?

- First answer: "like open for extension and close for modification? I don't know if that's the right one. But maybe we can do a separate method". Open/Closed is a miss; a separate method is the right direction, but where it lives was unclear.
- Second answer: "I'm not sure between ... the single responsibility or the D, which if I remember correctly would be the coupling ... we should have a separate class to handle that check". Both letters are misses, and D was described as coupling in general.
- Explained after the third miss: the Law of Demeter, with Tell, Don't Ask as its sibling; the method goes on `Airport` (`airport.offers(category)`), not on a new class. D is about depending on an abstraction, not about how deep the code reaches.

## Anchor

The learner reused the boxes from A02: "we'll still need to open the big box of airports ... and look into the fleet for the aircraft category ... the person looking into the aircraft box is going to stop looking as soon as it finds the first matching one. And then the airport box is going to have a city, so that city is going to be written down in a table. And the loop starts again". The duplicate was missing and was asked for. Learner: "the person in the table ... is gonna compare the Madrid in the box with the Madrid in the table, and it's not gonna add another Madrid. So the table is gonna stay with one Madrid".

## Cold re-ask

- Law of Demeter, and what the D in SOLID says.
- Generator expression versus list comprehension inside `any`: what the items are and how many get made.
- The three slots of a comprehension; the comparison in the front slot gives booleans, in the `if` it filters.
- `==` for equality; watch the auto-imports.
