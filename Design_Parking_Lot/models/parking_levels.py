# Represents one level in parking lot

class ParkingLevels:

    def __init__(self, level_number, spots):
        self.level_number = level_number
        self.spots = spots

    def find_spot(self, vehicle_type):
        for spot in self.spots:
            if spot.vehicle_can_fit(vehicle_type) and not spot.is_occupied:
                return spot
        return None

    def get_spot_by_id(self, spot_id):
        for spot in self.spots:
            if spot.spot_id == spot_id:
                return spot
        return None
        