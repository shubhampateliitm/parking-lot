$(document).ready(function() {
    updateStatus();
});

function updateStatus() {
    $.get('/api/status', function(data) {
        // Update parking lot grid
        const parkingLot = $('#parking-lot');
        parkingLot.empty();
        data.spots.forEach(spot => {
            const spotDiv = $('<div class="parking-spot"></div>');
            spotDiv.addClass(spot.is_free ? 'free' : 'occupied');
            spotDiv.html(`<div class="spot-id">${spot.id}</div><div class="spot-type">${spot.type}</div>`);
            if (!spot.is_free) {
                spotDiv.append(`<div class="vehicle-info">${spot.vehicle_license_plate}</div>`);
            }
            parkingLot.append(spotDiv);
        });

        // Update active tickets
        const activeTickets = $('#active-tickets');
        activeTickets.empty();
        data.tickets.forEach(ticket => {
            activeTickets.append(`<tr><td>${ticket.ticket_no}</td><td>${ticket.license_plate}</td><td>${ticket.entry_time}</td></tr>`);
        });

        // Update free spots
        const freeSpots = $('#free-spots');
        freeSpots.empty();
        for (const [spot_type, count] of Object.entries(data.free_spots)) {
            freeSpots.append(`<p>${spot_type}: ${count}</p>`);
        }
    });
}

function enterParking() {
    const licensePlate = $('#license-plate').val();
    const vehicleType = $('#vehicle-type').val();

    $.ajax({
        url: '/api/enter',
        type: 'POST',
        contentType: 'application/json',
        data: JSON.stringify({ license_plate: licensePlate, vehicle_type: vehicleType }),
        success: function(response) {
            alert(response.message);
            $('#license-plate').val('');
            updateStatus();
        },
        error: function(xhr) {
            alert('Error: ' + xhr.responseJSON.error);
        }
    });
}

function exitParking() {
    const ticketNumber = $('#ticket-number').val();

    $.ajax({
        url: '/api/exit',
        type: 'POST',
        contentType: 'application/json',
        data: JSON.stringify({ ticket_number: ticketNumber }),
        success: function(response) {
            alert(response.message);
            $('#ticket-number').val('');
            updateStatus();
        },
        error: function(xhr) {
            alert('Error: ' + xhr.responseJSON.error);
        }
    });
}
