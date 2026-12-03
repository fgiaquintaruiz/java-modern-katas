package com.fgiaquinta.katas.functional.methodref;

import java.util.List;
import java.util.TreeSet;

/**
 * Exercise M07 — Sorted unique registrations.
 *
 * <h2>Story</h2>
 * Ingrid plans maintenance. Inspection stickers are printed one per registration, in order, from a work log
 * where the same aircraft appears many times. She removes the repeats and sorts by hand; a duplicate got
 * through and one aircraft was booked into the hangar twice, blocking a slot.
 *
 * <h2>Statement</h2>
 * Return the distinct registrations in natural order as a {@code TreeSet}. A constructor reference is
 * REQUIRED for the collection supplier; a lambda is not accepted.
 *
 * <h2>Concepts</h2>
 * constructor reference ({@code TreeSet::new}) as a {@code Supplier}; {@code Collectors.toCollection}.
 *
 * <h2>Internals</h2>
 * TODO after solving: explain what happens inside the pipeline, not what the code does.
 * <h2>Anchor</h2>
 * TODO after solving: one sentence, your own image from a world you know, that ties this operation to its mechanism.
 */
public final class M07SortedUniqueRegistrations {

    private M07SortedUniqueRegistrations() {
    }

    public static TreeSet<String> sortedUniqueRegistrations(List<String> registrations) {
        throw new UnsupportedOperationException("Not solved yet");
    }
}
