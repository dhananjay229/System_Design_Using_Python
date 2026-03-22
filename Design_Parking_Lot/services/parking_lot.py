import threading
from models.ticket import Ticket
from datetime import datetime

class ParkingLot:

    def __init__(self, levels):
        self.levels = levels
        self.lock = threading.Lock()

    def park_vehicle(self,vehicle):
        with self.lock:
            for level in self.levels:
                spot = level.find_spot(vehicle.get_vehicle_type())
                if spot:
                    spot.vehicle_parked(vehicle)
                    return Ticket(spot.spot_id,vehicle.get_vehicle_number())
            return None

    def unpark_vehicle(self,ticket):
        with self.lock:
            for level in self.levels:
                spot = level.get_spot_by_id(ticket.spot_id)
                if spot:
                    spot.vehicle_unparked()
                    ticket.exit_time = datetime.now()
                    ticket.calculate_amount()
                    return ticket
            return None
            