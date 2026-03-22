from models.vehicle import Vehicle
from models.parking_spot import ParkingSpot
from models.parking_levels import ParkingLevels
from services.parking_lot import ParkingLot
from enums.spot_types import SpotType
from enums.vehicle_types import VehicleType

levels = [
    ParkingLevels(1, [ParkingSpot(1, SpotType.SMALL), ParkingSpot(2, SpotType.MEDIUM), ParkingSpot(3, SpotType.LARGE)]),
    ParkingLevels(2, [ParkingSpot(4, SpotType.SMALL), ParkingSpot(5, SpotType.MEDIUM), ParkingSpot(6, SpotType.LARGE)]),
    ParkingLevels(3, [ParkingSpot(7, SpotType.SMALL), ParkingSpot(8, SpotType.MEDIUM), ParkingSpot(9, SpotType.LARGE)])
]

parking_lot = ParkingLot(levels)
Vehicle = Vehicle("KA 01 AB 1234",VehicleType.CAR)
ticket = parking_lot.park_vehicle(Vehicle)
print(ticket.get_ticket())

print("\n===== PARKED TICKET =====")
print(ticket.get_ticket())
parking_lot.unpark_vehicle(ticket)
print("\n===== UNPARKED TICKET =====")
print(ticket.get_ticket())
