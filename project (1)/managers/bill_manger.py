from room_manager import RoomManager
from models.electricity import Electricity
from mess_manger import MessManager
from models.rent import Rent

class BillManager:
    def __init__(self,mess_manager: MessManager, room_manager: RoomManager):
        self.mess_manger = mess_manager
        self.room_manager = room_manager
        self.bills = []

    def food_charge(self, tenant_id):
        return self.mess_manger.tenent_food_charge(tenant_id)
    

    def electricity_bill(self, current_reading):
        elec = Electricity(5)
        elec.previous_reading = self.get_previous_electricity_reading(id)
        elec.current_reading = current_reading
        return elec.bill_amount
        
    def room_charge(self, tenant_id):
        return self.room_manager.get_tenent_rent(tenant_id)


    def total_bill(self, current_electric_reading, tenant_id = None):
        if tenant_id == None:
           pass
        else:
            food_charge = self.food_charge(tenant_id)
            room_charge = self.room_charge(tenant_id)
            electricity_bill = self.electricity_bill(current_electric_reading)
            rent = Rent(1, tenant_id, "aug", room_charge, food_charge+ electricity_bill, food_charge+room_charge+electricity_bill)
            self.bills.append(rent)
            
    def get_previous_electricity_reading(self, id):
        return 100

