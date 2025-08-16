import time
from .enums import TicketStatus

class ParkingTicket:
    def __init__(self, vehicle: 'Vehicle'):
        self.ticket_no = f"TICKET-{int(time.time())}"
        self.entry_time = time.time()
        self.exit_time = None
        self.amount = 0.0
        self.status = TicketStatus.ISSUED
        self.vehicle = vehicle
        self.payment = None
        self.entrance = None
        self.exit = None