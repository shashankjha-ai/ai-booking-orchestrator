# Import datetime primitives to calculate slot intervals and time deltas
from datetime import datetime, timedelta
# Import pytz timezone library to handle Daylight Saving Time safe conversions
import pytz
# Import typing helpers to contract method parameters
from typing import List, Dict, Any, Optional
# Import Pydantic V2 BaseModel, Field, and ConfigDict for schema validation
from pydantic import BaseModel, Field, ConfigDict

# Define Pydantic schema representing an individual calendar slot
class BookingSlot(BaseModel):
    # Enable Pydantic V2 configuration options
    model_config = ConfigDict(populate_by_name=True)
    
    # Unique slot identifier string
    slot_id: str
    # Immutable UTC ISO timestamp string for backend registry sync
    utc_iso: str
    # Localized display time formatted for client frontend UI
    local_display_time: str
    # Client native browser timezone identifier string
    client_timezone: str
    # Boolean flag indicating if slot is open or claimed
    is_available: bool

# Define Pydantic schema representing booking confirmation proof
class AppointmentConfirmation(BaseModel):
    # Enable Pydantic V2 configuration options
    model_config = ConfigDict(populate_by_name=True)
    
    # Unique booking tracking ID string
    booking_id: str
    # Prospect executive lead name
    lead_name: str
    # Client organization name
    company_name: str
    # Confirmed appointment UTC timestamp string
    confirmed_utc: str
    # Confirmed appointment client local display string
    client_local_time: str
    # Generated calendar invitation URL
    calendar_invite_url: str
    # Status confirmation string defaulting to CONFIRMED
    status: str = "CONFIRMED"

# Define orchestrator engine class encapsulating scheduling logic
class AutonomousBookingOrchestrator:
    # Initialize orchestrator with Cairo agency default timezone
    def __init__(self, agency_timezone: str = "Africa/Cairo"):
        # Instantiate PyTZ timezone object corresponding to Cairo agency headquarters
        self.agency_tz = pytz.timezone(agency_timezone)
        # Initialize in-memory set registry tracking locked UTC timestamps
        self.booked_slots_utc = set()

    # Define method to compute open slots projected into client native timezone
    def get_available_slots(self, target_date_str: str, client_tz_str: str = "Asia/Katmandu") -> List[BookingSlot]:
        # Instantiate PyTZ timezone object corresponding to client browser location
        client_tz = pytz.timezone(client_tz_str)
        # Parse target date string into datetime object
        base_date = datetime.strptime(target_date_str, "%Y-%m-%d")
        
        # Initialize empty list to accumulate computed booking slots
        slots = []
        # Iterate through Cairo agency discovery call hours (10 AM, 12 PM, 2 PM, 4 PM)
        for hour in [10, 12, 14, 16]:
            # Construct localized Cairo datetime object for given hour
            cairo_dt = self.agency_tz.localize(datetime(base_date.year, base_date.month, base_date.day, hour, 0))
            # Convert Cairo datetime strictly into immutable UTC coordinates
            utc_dt = cairo_dt.astimezone(pytz.UTC)
            # Project Cairo datetime into client native timezone coordinates
            client_dt = cairo_dt.astimezone(client_tz)
            
            # Format UTC datetime into standard ISO string
            slot_iso = utc_dt.isoformat()
            # Evaluate availability by checking if UTC ISO string exists in locked registry
            is_avail = slot_iso not in self.booked_slots_utc
            
            # Construct validated Pydantic BookingSlot object
            slots.append(BookingSlot(
                slot_id=f"slot_{target_date_str}_{hour}",
                utc_iso=slot_iso,
                local_display_time=client_dt.strftime("%I:%M %p (%Z)"),
                client_timezone=client_tz_str,
                is_available=is_avail
            ))
        # Return complete list of computed booking slots
        return slots

    # Define atomic locking method to secure an appointment slot
    def lock_appointment(self, lead_name: str, company: str, slot: BookingSlot) -> AppointmentConfirmation:
        # Check if requested slot is already marked as unavailable
        if not slot.is_available or slot.utc_iso in self.booked_slots_utc:
            # Raise ValueError exception to prevent double booking race conditions
            raise ValueError("Selected booking slot is already locked by another executive.")
            
        # Atomically register UTC timestamp in locked slots memory registry
        self.booked_slots_utc.add(slot.utc_iso)
        
        # Return validated Pydantic appointment confirmation object
        return AppointmentConfirmation(
            booking_id=f"realates_audit_{int(datetime.now().timestamp())}",
            lead_name=lead_name,
            company_name=company,
            confirmed_utc=slot.utc_iso,
            client_local_time=slot.local_display_time,
            calendar_invite_url=f"https://cal.realates.com/audit/invite?id={slot.slot_id}"
        )

# Instantiate singleton orchestrator engine instance
orchestrator = AutonomousBookingOrchestrator()
