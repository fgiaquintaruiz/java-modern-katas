package com.fgiaquinta.katas.functional.methodref;

import java.util.List;

/**
 * Exercise M01 — Parse all numbers.
 *
 * <h2>Story</h2>
 * Aisha is a gate agent. The gate scanner exports seat counts as text and the boarding sheet needs them as
 * numbers, in the same order. She retypes them before every flight; yesterday a slip turned 18 seats into
 * 81 and boarding stopped for a recount.
 *
 * <h2>Statement</h2>
 * Convert each string to an {@code Integer} and return the results in input order. A static method
 * reference is REQUIRED; a lambda is not accepted.
 *
 * <h2>Concepts</h2>
 * static method reference ({@code Integer::parseInt}) as a {@code Function<String, Integer>}.
 *
 * <h2>Internals</h2>
 * TODO after solving: explain what happens inside the pipeline, not what the code does.
 * <h2>Anchor</h2>
 * TODO after solving: one sentence, your own image from a world you know, that ties this operation to its mechanism.
 */
public final class M01ParseAllNumbers {

    private M01ParseAllNumbers() {
    }

    public static List<Integer> parseAll(List<String> raw) {
        throw new UnsupportedOperationException("Not solved yet");
    }
}
