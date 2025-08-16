from abc import ABC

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
