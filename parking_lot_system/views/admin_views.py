from flask import Blueprint, render_template
from parking_lot_system.services import ParkingLotService

from parking_lot_system.repositories import SpotRepository, TicketRepository

admin_bp = Blueprint('admin', __name__)
parking_lot_service = ParkingLotService(SpotRepository(), TicketRepository())

@admin_bp.route('/')
def admin_portal():
    spots = parking_lot_service.get_all_spots()
    tickets = parking_lot_service.get_all_tickets()
    total_revenue = parking_lot_service.get_total_revenue()
    return render_template('admin.html', spots=spots, tickets=tickets, total_revenue=total_revenue)
