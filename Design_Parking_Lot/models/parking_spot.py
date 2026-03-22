class ParkingSpot:

    def __init__(self, spot_id, spot_type):
        self.spot_id = spot_id
        self.spot_type = spot_type
        self.is_occupied = False
        self.vehicle = None

    def vehicle_can_fit(self, vehicle_type):
        from enums.vehicle_types import VehicleType
        from enums.spot_types import SpotType

        return (
            (vehicle_type == VehicleType.BIKE and self.spot_type == SpotType.SMALL) or
            (vehicle_type == VehicleType.CAR and self.spot_type == SpotType.MEDIUM) or
            (vehicle_type == VehicleType.TRUCK and self.spot_type == SpotType.LARGE)
        )

    def vehicle_parked(self,vehicle):
        if self.vehicle_can_fit(vehicle.get_vehicle_type()):
            self.vehicle = vehicle
            self.is_occupied = True
        else:
            print("Vehicle {} cannot fit in this spot {}".format(vehicle.get_vehicle_type(), self.spot_type))

    def vehicle_unparked(self):
        if self.is_occupied:
            self.vehicle = None
            self.is_occupied = False
        else:
            print("Spot is already empty")
            
