package com.fgiaquinta.katas.streams.reduction;

import com.fgiaquinta.katas.domain.Charter;

import java.util.List;
import java.util.LongSummaryStatistics;

/**
 * Exercise C02 — Charter Duration Stats.
 *
 * <h2>Story</h2>
 * Lucía runs night dispatch. For crew rostering she needs to know how many charters there are, how many
 * days they add up to, the shortest, the longest and the average. She works out each figure separately from
 * the same list, and the roster is published late every week.
 *
 * <h2>Statement</h2>
 * Given a list of {@link Charter}, compute summary statistics (count, sum, min, average, max) of
 * {@code days()} across all charters in a single pass, returned as a {@link LongSummaryStatistics}.
 *
 * <h2>Concepts</h2>
 * {@code summaryStatistics()} as a single-pass mutable reduction; empty-input sentinel values explain why min/max aren't {@code 0}; {@code LongSummaryStatistics} as a mutable container merged via {@code combine()} in parallel.
 *
 * <h2>Internals</h2>
 * TODO after solving: explain what happens inside the pipeline, not what the code does.
 * <h2>Anchor</h2>
 * TODO after solving: one sentence, your own image from a world you know, that ties this operation to its mechanism.
 */
public final class C02CharterDurationStats {

    private C02CharterDurationStats() {
    }

    public static LongSummaryStatistics durationStats(List<Charter> charters) {
        throw new UnsupportedOperationException("Not solved yet");
    }
}
