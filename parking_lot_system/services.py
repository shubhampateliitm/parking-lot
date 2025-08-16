from .repositories import SpotRepository, TicketRepository
from .database import Spot, Ticket
from .enums import TicketStatus
import time
from config import Config

class ParkingLotService:
    def __init__(self, spot_repository: SpotRepository, ticket_repository: TicketRepository):
        self.spot_repository = spot_repository
        self.ticket_repository = ticket_repository

    def get_all_spots(self):
        return self.spot_repository.get_all()

    def get_spot_by_id(self, spot_id):
        return self.spot_repository.get_by_id(spot_id)

    def add_spot(self, spot_type):
        if spot_type not in ['Compact', 'Large', 'MotorCycleSpot', 'Handicapped']:
            raise ValueError('Invalid spot type')
        
        new_spot = Spot(spot_type=spot_type)
        return self.spot_repository.add(new_spot)

    def remove_spot(self, spot_id):
        spot = self.get_spot_by_id(spot_id)
        if spot:
            self.spot_repository.delete(spot)

    def get_all_active_tickets(self):
        return self.ticket_repository.get_all_active_tickets()

    def get_all_tickets(self):
        return self.ticket_repository.get_all()

    def get_total_revenue(self):
        paid_tickets = self.ticket_repository.get_all_paid_tickets()
        total_revenue = sum(ticket.amount for ticket in paid_tickets if ticket.amount is not None)
        return total_revenue

    def find_free_spot(self, spot_type):
        return self.spot_repository.find_free_spot(spot_type)

    def issue_ticket(self, vehicle, spot):
        ticket_no = f"TICKET-{int(time.time())}"
        new_ticket = Ticket(
            ticket_no=ticket_no,
            license_plate=vehicle.license_no,
            entry_time=time.time(),
            status=TicketStatus.ISSUED.name
        )
        spot.is_free = False
        spot.vehicle_license_plate = vehicle.license_no
        self.ticket_repository.add(new_ticket)
        # The spot is already in the session, so we can just commit
        self.spot_repository.add(spot) 
        return new_ticket

    def process_payment(self, ticket_no):
        ticket = self.ticket_repository.find_by_ticket_no(ticket_no)
        if not ticket:
            raise ValueError("Invalid ticket number")

        spot = self.spot_repository.find_by_vehicle_license_plate(ticket.license_plate)
        if not spot:
            raise ValueError("Could not find spot associated with the ticket")

        hourly_rate = Config.HOURLY_RATES.get(spot.spot_type, 5.0) # Default to 5.0 if not found

        ticket.exit_time = time.time()
        duration_hours = (ticket.exit_time - ticket.entry_time) / 3600
        ticket.amount = duration_hours * hourly_rate
        ticket.status = TicketStatus.PAID.name
        self.ticket_repository.add(ticket)
        return ticket

    def free_up_spot(self, ticket_no):
        ticket = self.ticket_repository.find_by_ticket_no(ticket_no)
        if not ticket:
            raise ValueError("Invalid ticket number")

        spot = self.spot_repository.find_by_vehicle_license_plate(ticket.license_plate)
        if spot:
            spot.is_free = True
            spot.vehicle_license_plate = None
            self.spot_repository.add(spot)