from datetime import datetime

class Ticket:

    def __init__(self,spot_id,vehicle_number):
        self.spot_id = spot_id
        self.vehicle_number = vehicle_number
        self.entry_time = datetime.now()
        self.exit_time = None
        self.amount = 0

    def calculate_amount(self):
        self.amount = (self.exit_time - self.entry_time).total_seconds() * 10

    def get_ticket(self):
        return {
            "spot_id": self.spot_id,
            "vehicle_number": self.vehicle_number,
            "entry_time": self.entry_time,
            "exit_time": self.exit_time,
            "amount": self.amount
        }
    