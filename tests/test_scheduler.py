# Import pytest unit testing framework
import pytest
# Import singleton orchestrator instance
from src.scheduler import orchestrator

# Define test function verifying timezone projection math and availability
def test_slot_generation_and_timezone_math():
    # Fetch slots for Nepal timezone
    slots = orchestrator.get_available_slots("2026-07-01", "Asia/Katmandu")
    # Assert exactly 4 discovery call slots were computed
    assert len(slots) == 4
    # Assert first slot is open
    assert slots[0].is_available is True
    # Assert display string contains Nepal time indication
    assert "NPT" in slots[0].local_display_time or "+0545" in slots[0].local_display_time

# Define test function verifying atomic slot locking prevents double bookings
def test_atomic_slot_locking():
    # Fetch open slots
    slots = orchestrator.get_available_slots("2026-07-02", "Asia/Dubai")
    slot = slots[0]
    # Lock slot for lead A
    conf = orchestrator.lock_appointment("Lead A", "Company A", slot)
    # Assert confirmation status is CONFIRMED
    assert conf.status == "CONFIRMED"
    # Attempt to lock identical slot for lead B expecting ValueError
    with pytest.raises(ValueError):
        orchestrator.lock_appointment("Lead B", "Company B", slot)
