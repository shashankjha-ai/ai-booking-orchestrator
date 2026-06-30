# Import JSON helper for formatted logging
import json
# Import singleton orchestrator engine instance
from src.scheduler import orchestrator

# Define verification test runner function
def test_booking():
    # Print header indicating calendar orchestrator test
    print("=== REALATES AI SYSTEMS: AUTONOMOUS CALENDAR & BOOKING ORCHESTRATOR ===")
    
    # Define client timezone representing Nepal candidate base
    client_tz = "Asia/Katmandu"
    # Define target test scheduling date
    target_date = "2026-06-30"
    
    # Print trace checking slots
    print(f"\n--- Checking Available Audit Slots for {target_date} (Client TZ: {client_tz}) ---")
    # Fetch available slots projected to Nepal time
    slots = orchestrator.get_available_slots(target_date, client_tz)
    # Iterate through slot array
    for s in slots:
        # Print slot status and localized time
        print(f"[{'AVAILABLE' if s.is_available else 'LOCKED'}] {s.slot_id}: Cairo Time converted to -> {s.local_display_time}")

    # Select first open slot
    chosen_slot = slots[0]
    # Print trace locking slot
    print(f"\n--- Locking Slot {chosen_slot.slot_id} for Executive Lead ---")
    # Execute atomic appointment locking
    confirmation = orchestrator.lock_appointment(
        lead_name="Shashank Jha",
        company="Nepal Automation Tech",
        slot=chosen_slot
    )
    # Print formatted confirmation JSON dump
    print(json.dumps(confirmation.model_dump(), indent=2))

# Execute runner if script invoked directly
if __name__ == "__main__":
    # Run test booking verification
    test_booking()
