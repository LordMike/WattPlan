"""Minute-to-slot conversion for optional loads."""

from custom_components.wattplan.optional_slots import optional_load_slots


def test_gap_rounds_up_to_whole_slots() -> None:
    """A gap is never shorter than configured: 7 min with 15 min slots is one slot."""
    slots = optional_load_slots(
        duration_minutes=60, run_within_hours=2, min_gap_minutes=7, slot_minutes=15
    )
    assert (slots.duration, slots.start_before, slots.min_gap) == (4, 8, 1)
    assert optional_load_slots(
        duration_minutes=60, run_within_hours=2, min_gap_minutes=0, slot_minutes=15
    ).min_gap == 0
