from enum import Enum, auto
from abc import ABC, abstractmethod
import threading
import time

class PaymentStatus(Enum):
    COMPLETED = auto()
    FAILED = auto()
    PENDING = auto()
    UNPAID = auto()
    REFUNDED = auto()


class AccountStatus(Enum):
    ACTIVE = auto()
    CLOSED = auto()
    CANCELED = auto()
    BLACKLISTED = auto()
    NONE = auto()

class TicketStatus(Enum):
    ISSUED = auto()
    IN_USE = auto()
    PAID = auto()
    VALIDATED = auto()
    CANCELLED = auto()
    REFUNDED = auto()


class Address:
    def __init__(self, zip_code: str, address: str, phone: str, email: str):
        self.zip_code = zip_code
        self.address = address
        self.phone = phone
        self.email = email

class Person:
    def __init__(self, name: str, address: Address):
        self.name = name
        self.address = address


class ParkingSpot(ABC):
    def __init__(self, spot_id: int):
        self.id = spot_id
        self.is_free = True
        self.vehicle = None

    def assign_vehicle(self, vehicle: 'Vehicle'):
        """Assigns a vehicle to this parking spot."""
        self.vehicle = vehicle
        self.is_free = False

    def remove_vehicle(self):
        """Removes a vehicle from this parking spot."""
        self.vehicle = None
        self.is_free = True


class Handicapped(ParkingSpot):
    pass

class Compact(ParkingSpot):
    pass


class Large(ParkingSpot):
    pass
    
class MotorCycleSpot(ParkingSpot):
    pass
    

class Vehicle(ABC):
    def __init__(self, license_no: str):
        self.license_no = license_no
        self.ticket = None

    def assign_ticket(self, ticket: 'ParkingTicket'):
        """Assigns a parking ticket to the vehicle."""
        self.ticket = ticket

class Car(Vehicle):
    pass

class Truck(Vehicle):
    pass
    
class Bike(Vehicle):
    pass
    
class Van(Vehicle):
    pass
    

class Account:
    def __init__(self, user_name: str, password: str, person: Person, status: AccountStatus = AccountStatus.ACTIVE):
        self.user_name = user_name
        self.password = password
        self.person = person
        self.status = status

    def reset_password(self, new_password):
        """Resets the account password."""
        self.password = new_password


class Admin(Account):
    def __init__(self, user_name: str, password: str, person: Person, parking_lot: 'ParkingLot'):
        super().__init__(user_name, password, person)
        self.parking_lot = parking_lot

    def add_parking_spot(self, spot: ParkingSpot):
        """Adds a parking spot to the parking lot."""
        self.parking_lot.add_parking_spot(spot)

    def add_display_board(self, board: 'DisplayBoard'):
        """Adds a display board to the parking lot."""
        self.parking_lot.add_display_board(board)

    def add_entrance(self, entrance: 'Entrance'):
        """Adds an entrance to the parking lot."""
        self.parking_lot.add_entrance(entrance)

    def add_exit(self, exit_panel: 'Exit'):
        """Adds an exit to the parking lot."""
        self.parking_lot.add_exit(exit_panel)

    
class DisplayBoard:
    def __init__(self, board_id: int):
        self.id = board_id
        self.parking_spots = {}

    def add_parking_spot(self, spot_type: str, spots: list[ParkingSpot]):
        """Adds a list of parking spots of a certain type to the display board."""
        self.parking_spots[spot_type] = spots

    def show_free_slot(self):
        """Displays the number of free slots for each spot type."""
        for spot_type, spots in self.parking_spots.items():
            free_spots = sum(1 for spot in spots if spot.is_free)
            print(f"Free {spot_type} spots: {free_spots}")


class ParkingRate:
    def __init__(self, hourly_rate: float):
        self.rate = hourly_rate

    def calculate(self, ticket: 'ParkingTicket'):
        """Calculates the parking fee based on the duration."""
        duration_hours = (ticket.exit_time - ticket.entry_time) / 3600
        return duration_hours * self.rate


class Entrance:
    def __init__(self, entrance_id: int):
        self.id = entrance_id

    def get_ticket(self, vehicle: Vehicle) -> 'ParkingTicket':
        """Generates a new parking ticket for a vehicle."""
        ticket = ParkingTicket(vehicle)
        vehicle.assign_ticket(ticket)
        return ticket


class Exit:
    def __init__(self, exit_id: int):
        self.id = exit_id

    def validate_ticket(self, ticket: 'ParkingTicket') -> bool:
        """Validates a parking ticket."""
        if ticket.status == TicketStatus.PAID:
            ticket.status = TicketStatus.VALIDATED
            return True
        return False


class ParkingTicket:
    def __init__(self, vehicle: Vehicle):
        self.ticket_no = f"TICKET-{int(time.time())}"
        self.entry_time = time.time()
        self.exit_time = None
        self.amount = 0.0
        self.status = TicketStatus.ISSUED
        self.vehicle = vehicle
        self.payment = None
        self.entrance = None
        self.exit = None


class Payment:
    def __init__(self, amount: float):
        self.amount = amount
        self.status = PaymentStatus.PENDING
        self.timestamp = time.time()

    @abstractmethod
    def initiate_transaction(self):
        pass

class Cash(Payment):
    def initiate_transaction(self):
        """Initiates a cash transaction."""
        self.status = PaymentStatus.COMPLETED
        print("Cash payment successful.")

class CreditCard(Payment):
    def initiate_transaction(self):
        """Initiates a credit card transaction."""
        # In a real system, this would involve a payment gateway.
        self.status = PaymentStatus.COMPLETED
        print("Credit card payment successful.")


class ParkingLot:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            with cls._lock:
                if not cls._instance:
                    cls._instance = super(ParkingLot, cls).__new__(cls)
        return cls._instance

    def __init__(self, lot_id: str, name: str, address: Address, parking_rate: ParkingRate):
        if not hasattr(self, 'initialized'):  # To avoid re-initialization
            self.id = lot_id
            self.name = name
            self.address = address
            self.parking_rate = parking_rate
            self.entrances = {}
            self.exits = {}
            self.spots = {}
            self.tickets = {}
            self.display_boards = []
            self.initialized = True

    def add_entrance(self, entrance: Entrance):
        """Adds an entrance to the parking lot."""
        self.entrances[entrance.id] = entrance

    def add_exit(self, exit_panel: Exit):
        """Adds an exit to the parking lot."""
        self.exits[exit_panel.id] = exit_panel

    def add_parking_spot(self, spot: ParkingSpot):
        """Adds a parking spot to the parking lot."""
        self.spots[spot.id] = spot

    def add_display_board(self, board: DisplayBoard):
        """Adds a display board to the parking lot."""
        self.display_boards.append(board)

    def get_parking_ticket(self, vehicle: Vehicle, entrance_id: int) -> ParkingTicket:
        """Issues a parking ticket to a vehicle at a specific entrance."""
        if entrance_id not in self.entrances:
            raise ValueError("Invalid entrance ID")
        
        entrance = self.entrances[entrance_id]
        ticket = entrance.get_ticket(vehicle)
        self.tickets[ticket.ticket_no] = ticket
        return ticket

    def is_full(self, spot_type: type) -> bool:
        """Checks if the parking lot is full for a specific spot type."""
        for spot in self.spots.values():
            if isinstance(spot, spot_type) and spot.is_free:
                return False
        return True

    def find_free_spot(self, spot_type: type) -> ParkingSpot:
        """Finds a free parking spot of a specific type."""
        for spot in self.spots.values():
            if isinstance(spot, spot_type) and spot.is_free:
                return spot
        return None

    def process_payment(self, ticket_no: str, payment_method: Payment):
        """Processes the payment for a parking ticket."""
        if ticket_no not in self.tickets:
            raise ValueError("Invalid ticket number")
        
        ticket = self.tickets[ticket_no]
        ticket.exit_time = time.time()
        ticket.amount = self.parking_rate.calculate(ticket)
        
        payment_method.amount = ticket.amount
        payment_method.initiate_transaction()
        
        if payment_method.status == PaymentStatus.COMPLETED:
            ticket.status = TicketStatus.PAID
            ticket.payment = payment_method
        else:
            raise Exception("Payment failed")

    def free_spot(self, ticket_no: str):
        """Frees up a parking spot after a vehicle exits."""
        if ticket_no not in self.tickets:
            raise ValueError("Invalid ticket number")
        
        ticket = self.tickets[ticket_no]
        if ticket.status != TicketStatus.VALIDATED:
            raise Exception("Ticket not validated")
            
        for spot in self.spots.values():
            if spot.vehicle == ticket.vehicle:
                spot.remove_vehicle()
                break