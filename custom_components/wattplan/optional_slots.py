"""Convert optional load settings from minutes to planner slots.

Shared by the planner request builder and the subentry form, so the form only
rejects settings the planner cannot place.
"""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class OptionalLoadSlots:
    """An optional load's duration, start window and option gap in slots."""

    duration: int
    start_before: int
    min_gap: int

    def max_options(self) -> int:
        """Return how many non-overlapping options fit in the start window.

        Options are spaced start-to-start by at least the gap and never closer
        than one duration, matching the optimizer.
        """
        latest_start = self.start_before - self.duration
        if latest_start < 0:
            return 0
        return 1 + latest_start // max(self.min_gap, self.duration)


def optional_load_slots(
    *,
    duration_minutes: float,
    run_within_hours: float,
    min_gap_minutes: float,
    slot_minutes: int,
) -> OptionalLoadSlots:
    """Return the slot counts the planner uses for one optional load."""
    return OptionalLoadSlots(
        duration=max(1, int(round(float(duration_minutes) / slot_minutes))),
        start_before=max(1, int(round(float(run_within_hours) * 60 / slot_minutes))),
        # Round up so the gap is never shorter than configured.
        min_gap=max(0, math.ceil(float(min_gap_minutes) / slot_minutes)),
    )
