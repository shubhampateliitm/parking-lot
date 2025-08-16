from .entities import Person
from .enums import AccountStatus
from .spots import ParkingSpot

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
