package com.fgiaquinta.katas.kt.language

/** Stub: the shape (properties, companion constant, method) is yours to design. */
class Holder

/**
 * Exercise E01 (Kotlin twin) — final three ways.
 *
 * Story: Noor is a junior developer on the dispatch tools. She marked a registration list as fixed and
 * assumed nobody could change it; a colleague's code added an aircraft to it anyway, and the night manifest
 * showed a registration that was never assigned. She needs to know what her marking actually promised.
 *
 * Statement: Design [Holder] and implement [hold]: the holder keeps the given list, as it is, in a
 * property named `registrations`, declares a method `describe(): String`, and exposes a compile-time
 * constant `CAPACITY` in its companion object.
 *
 * Concepts: classes and members are final by default and `open` opts in (the opposite of Java); `val`
 * freezes the reference, not the contents; `const val` becomes a public static final field, a plain
 * `val` in a companion becomes a private static field behind a getter.
 *
 * Internals: TODO: fill after solving.
 *
 * Anchor: TODO: your own image, written by you.
 */
fun hold(registrations: MutableList<String>): Holder = TODO("Not solved yet")
