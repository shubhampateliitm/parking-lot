from .database import db, Spot, Ticket

class BaseRepository:
    def __init__(self, model):
        self.model = model

    def get_all(self):
        return self.model.query.all()

    def get_by_id(self, id):
        return self.model.query.get(id)

    def add(self, entity):
        db.session.add(entity)
        db.session.commit()
        return entity

    def delete(self, entity):
        db.session.delete(entity)
        db.session.commit()

class SpotRepository(BaseRepository):
    def __init__(self):
        super().__init__(Spot)

    def find_free_spot(self, spot_type):
        return self.model.query.filter_by(spot_type=spot_type, is_free=True).first()

    def find_by_vehicle_license_plate(self, license_plate):
        return self.model.query.filter_by(vehicle_license_plate=license_plate).first()

class TicketRepository(BaseRepository):
    def __init__(self):
        super().__init__(Ticket)

    def get_all_active_tickets(self):
        return self.model.query.filter(self.model.status != 'PAID').all()

    def get_all_paid_tickets(self):
        return self.model.query.filter_by(status='PAID').all()

    def find_by_ticket_no(self, ticket_no):
        return self.model.query.filter_by(ticket_no=ticket_no).first()
