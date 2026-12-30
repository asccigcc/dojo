from dojo_helper import part  # also puts work/ on the import path

import practice


def named(owner, *names):
    """Finds the PEP 8 name, falling back to the starter's name while you refactor."""
    return next(getattr(owner, name) for name in names if hasattr(owner, name))


def test_tracks_the_latest_fill():
    tracker = named(practice, "RefillTracker", "refill_tracker")()
    add = named(tracker, "add_fill", "addFill")
    add("rx1", 5)
    add("rx1", 2)
    assert named(tracker, "last_fill", "lastFill")("rx1") == 5


def test_unknown_prescription_has_no_fill():
    tracker = named(practice, "RefillTracker", "refill_tracker")()
    assert named(tracker, "last_fill", "lastFill")("rx9") is None
