package com.fgiaquinta.katas.kt.collections

import com.fgiaquinta.katas.domain.Aircraft
import java.util.NavigableSet

/**
 * Exercise D05 (Kotlin twin) — Registrations ordered by length, then alphabetically.
 *
 * Story: Ingrid plans maintenance. Hangar labels are filed by registration, shortest first and then
 * alphabetically, and the same registration typed in a different case must count once. Her list has the
 * same aircraft in capitals and in lower case, two labels were printed, and a job was signed off against
 * the wrong one.
 *
 * Statement: Return the registrations of the given aircraft as a navigable set ordered by length first
 * and then alphabetically ignoring case. Two registrations that differ only in case are the same element.
 *
 * Concepts: sortedSetOf(comparator, ...) and toSortedSet(comparator) return a java.util.TreeSet (typed
 * SortedSet, so declare NavigableSet or TreeSet to reach higher/lower); compareBy<String> { it.length }
 * combined with thenBy(String.CASE_INSENSITIVE_ORDER); the comparator, not equals, decides duplicates.
 *
 * Internals: TODO: fill after solving.
 *
 * Anchor: TODO: your own image, written by you.
 */
fun orderedRegistrations(fleet: List<Aircraft>): NavigableSet<String> =
    TODO("Not solved yet")
