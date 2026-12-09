# Exercise log: Kotlin twin D01 lastBoardedFirst

Source: [D01BoardingQueue.kt](../../src/main/kotlin/com/fgiaquinta/katas/kt/collections/D01BoardingQueue.kt), test: [D01BoardingQueueTest.kt](../../src/test/kotlin/com/fgiaquinta/katas/kt/collections/D01BoardingQueueTest.kt), Java original: [log](collections-d01-boarding-queue.md).

Format: Kotlin twin as spaced repetition, comparison mode. The learner arrived with a green solution; the session compared it with one alternative. Opened 2026-12-03, closed 2026-12-09.

Story: Aisha is a gate agent who needs the last few passengers who boarded, most recent first, and today reads the boarding sheet backwards while the departure waits.

## Solution shown

`boardingOrder.asReversed().take(n).toCollection(ArrayDeque())`, six tests green. An earlier loop version with `addFirst` was also correct; the assistant first told the learner to restore it and then withdrew that as too strong, since both pass the same tests.

## Comparison

Question: how many times are the last `n` passengers copied before they sit in the `ArrayDeque`, and which step makes each copy?

- First answer: "in the as reversed, it could be one copy, and then in the take another copy". One of the two was wrong and the third step was not counted. The learner asked what "which step makes each copy" meant; a copy was defined as a step that builds a new container and writes the elements into it, against a step that only looks.
- Second answer, after opening the definitions: "the as reverse, I believe it only looks, it's a view. The take, I think it does a copy, and then the last step to collection definitely is doing a new copy". All three right: two copies.
- Alternative proposed: `asSequence()` between `asReversed()` and `take(n)`, so that `take` becomes lazy and `toCollection` is the only copy. Tradeoff: one more call in the chain to save a short-lived list of `n` items. The learner chose it: "I like more the lazy solution". Six tests green.

## Debugger detour

The learner asked how to see in debug mode which steps hold state. Stepping line by line showed only `boardingOrder` and `n`, because the intermediate results have no name. Evaluating the chain one step at a time showed `ReversedListReadOnly`, the sequence object, `TakeSequence` with the fields `sequence` and `count = 2`, and an `ArrayDeque` of size 2. The reversed view looks as if it holds the three names, because the debugger asks any list for its items; that was pointed out as a trap.

## Internals exchange

- What the first three steps return. The wording "leaves in memory" was not understood and was rephrased. Learner: "those objects are references to the boarding passengers list ... The as reverse is returning a view, which the as sequence then passes to the take method". Clear.
- Where the passengers are read. Learner: "when we hit the toCollection point". Right, but the count was missing. Second answer: "the take method that limits the list to 2 ... to collection is processing the result of the take call". Unclear: it read as if `take` had already prepared a list. Asked what happens when a third passenger is requested, the learner guessed "maybe returns an empty object back, because it's not returning a boolean". This was a library gap, so it was told: a sequence is read through an iterator, `hasNext` does return a boolean, and `take` answers yes only while its counter is above zero and the step behind still has elements.
- `n` larger than the queue. First answer described the result, not the cause. After the iterator explanation: "behind it should close the loop, because it's not going to return any passenger anymore after the 3 had passed down to the collection". Clear.

## Principle question

Question: the `take` object is a sequence, holds a reference to another sequence and adds a countdown; which pattern is that, and why not the one that makes one interface look like another?

- First answer: "decorator one, because it's adding the behavior, like wrapping the behavior of the previous sequence and adding its own new one". The name and the reason were right; the contrast with the other pattern was not answered, since both wrap.
- The learner asked for it to be watered down. Two scenes were given, a phone case and a travel plug. Learner: "The first scene is the take, which is the decorator pattern, and the second one is the adapter. Like literally, you have an adapter to plug in the charger". Clear.

## Anchor

Learner: "a packaging pipeline that receives like 10 balls ... In the package we only fit 3 balls ... the take only allows 3 balls to pass into the package. Then we close the package and we deliver it. Also, in the case that we only have 3 balls down the pipeline, it's gonna let it pass into the package, and in the same way the pipeline stops because you don't have any more balls next". The image covers both ways the loop ends; it does not cover the reversal.

## Cold re-ask

- A sequence is read through `hasNext` and `next`; `hasNext` returns a boolean.
- The two conditions under which `take` stops.
- Why the debugger shows items inside a view that holds none.
- Decorator versus Adapter, passed today; ask once more cold.
