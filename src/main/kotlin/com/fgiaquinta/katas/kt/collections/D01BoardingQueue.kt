package com.fgiaquinta.katas.kt.collections

/**
 * Exercise D01 (Kotlin twin) — Boarding queue and last boarded.
 *
 * Story: Aisha is a gate agent. Passengers board in the order they are listed, and when a bag is found
 * on the jet bridge she needs the last few who boarded, most recent first. Today she reads the boarding
 * sheet backwards from the bottom, and the departure waits while she does.
 *
 * Statement: Passengers board a charter flight in the order of the given list, first in, first out.
 * Return the last [n] passengers who boarded, most recent first, as a Kotlin [ArrayDeque]. The input
 * list must not be modified.
 *
 * Concepts: kotlin.collections.ArrayDeque, not java.util.ArrayDeque: it is a MutableList, so besides
 * addFirst/addLast/removeFirst/removeLast it supports index access (deque[0]); the same class works as
 * queue and as stack.
 *
 * Internals:
 * 1. asReversed returns a view, and asSequence passes it on to take. The objects these three steps
 *    return are only references back to the boarding list; none of them holds passengers.
 * 2. The passengers are read when toCollection is reached. take limits them to n, and toCollection
 *    uses what take lets through to build the final result.
 * 3. When n is larger than the queue, the step behind take closes the loop, because it has no more
 *    passengers to return after all of them have been passed down to the collection.
 *
 * Anchor: A packaging line for ping pong balls: the package fits three, so even with ten or twenty
 * balls on the line take lets only three pass into the package, then the package is closed and
 * delivered; and if only three balls come down the line they all pass, and the line stops because
 * there are no more balls behind.
 *
 * Log: `docs/log/kt-collections-d01-boarding-queue.md`
 */
fun lastBoardedFirst(boardingOrder: List<String>, n: Int): ArrayDeque<String> =
    boardingOrder
        .asReversed()
        .asSequence()
        .take(n)
        .toCollection(ArrayDeque())
