from flask import Blueprint, jsonify, request
from parking_lot_system.services import ParkingLotService
from parking_lot_system.domain import Car, Truck, Bike
from parking_lot_system.repositories import SpotRepository, TicketRepository
from config import Config
import time

import logging

api_bp = Blueprint('api', __name__)
parking_lot_service = ParkingLotService(SpotRepository(), TicketRepository())

@api_bp.route('/status', methods=['GET'])
def get_status():
    spots = parking_lot_service.get_all_spots()
    tickets = parking_lot_service.get_all_active_tickets()

    spot_data = [
        {
            'id': spot.id,
            'type': spot.spot_type,
            'is_free': spot.is_free,
            'vehicle_license_plate': spot.vehicle_license_plate
        }
        for spot in spots
    ]

    ticket_data = [
        {
            'ticket_no': ticket.ticket_no,
            'license_plate': ticket.license_plate,
            'entry_time': time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(ticket.entry_time))
        }
        for ticket in tickets
    ]

    free_spots = {}
    for spot_type in ['Compact', 'Large', 'MotorCycleSpot', 'Handicapped']:
        free_spots[spot_type] = len([s for s in spots if s.spot_type == spot_type and s.is_free])

    return jsonify({
        'spots': spot_data,
        'tickets': ticket_data,
        'free_spots': free_spots
    })

@api_bp.route('/spots', methods=['GET'])
def get_spots():
    spots = parking_lot_service.get_all_spots()
    spot_data = [
        {
            'id': spot.id,
            'type': spot.spot_type
        }
        for spot in spots
    ]
    return jsonify({'spots': spot_data})

@api_bp.route('/spots', methods=['POST'])
def add_spot():
    data = request.get_json()
    spot_type = data['spot_type']
    try:
        new_spot = parking_lot_service.add_spot(spot_type)
        logging.info(f"Added new {spot_type} spot with ID {new_spot.id}")
        return jsonify({'message': f'{spot_type} spot added with ID {new_spot.id}'})
    except ValueError as e:
        logging.error(f"Error adding spot: {e}")
        return jsonify({'error': str(e)}), 400

@api_bp.route('/spots/<int:spot_id>', methods=['DELETE'])
def remove_spot(spot_id):
    parking_lot_service.remove_spot(spot_id)
    logging.info(f"Removed spot with ID {spot_id}")
    return jsonify({'message': f'Spot {spot_id} removed'})

@api_bp.route('/enter', methods=['POST'])
def enter_parking():
    data = request.get_json()
    license_plate = data['license_plate']
    vehicle_type = data['vehicle_type']

    vehicle_class_map = {
        'Car': (Car, 'Compact'),
        'Truck': (Truck, 'Large'),
        'Bike': (Bike, 'MotorCycleSpot')
    }

    if vehicle_type not in vehicle_class_map:
        logging.warning(f"Invalid vehicle type received: {vehicle_type}")
        return jsonify({'error': 'Invalid vehicle type'}), 400

    vehicle_class, spot_type = vehicle_class_map[vehicle_type]

    free_spot = parking_lot_service.find_free_spot(spot_type)
    if not free_spot:
        logging.info(f"No free {spot_type} spots available for vehicle {license_plate}")
        return jsonify({'error': f'Sorry, the parking lot is full for {vehicle_type}s'}), 400

    vehicle = vehicle_class(license_no=license_plate)
    ticket = parking_lot_service.issue_ticket(vehicle, free_spot)
    logging.info(f"Issued ticket {ticket.ticket_no} to vehicle {license_plate} in spot {free_spot.id}")

    return jsonify({
        'message': f'{vehicle_type} {license_plate} entered and parked in spot {free_spot.id}',
        'ticket_no': ticket.ticket_no
    })

@api_bp.route('/exit', methods=['POST'])
def exit_parking():
    data = request.get_json()
    ticket_no = data['ticket_number']

    try:
        ticket = parking_lot_service.process_payment(ticket_no)
        parking_lot_service.free_up_spot(ticket_no)
        logging.info(f"Vehicle with ticket {ticket_no} has exited.")
        return jsonify({
            'message': f'Vehicle with ticket {ticket_no} has exited. Amount to pay: ${ticket.amount:.2f}'
        })
    except ValueError as e:
        logging.error(f"Error processing exit for ticket {ticket_no}: {e}")
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        logging.critical(f"Unexpected error processing exit for ticket {ticket_no}: {e}", exc_info=True)
        return jsonify({'error': 'An unexpected error occurred'}), 500
