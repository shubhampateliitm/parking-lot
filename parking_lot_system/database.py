from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Spot(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    spot_type = db.Column(db.String(50), nullable=False)
    is_free = db.Column(db.Boolean, default=True, nullable=False)
    vehicle_license_plate = db.Column(db.String(20), nullable=True)

class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ticket_no = db.Column(db.String(50), unique=True, nullable=False)
    license_plate = db.Column(db.String(20), nullable=False)
    entry_time = db.Column(db.Float, nullable=False)
    exit_time = db.Column(db.Float, nullable=True)
    amount = db.Column(db.Float, nullable=True)
    status = db.Column(db.String(20), nullable=False)
