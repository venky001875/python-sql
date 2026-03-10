class Rent:
    def __init__(self,rent_id,room_id,month,base_rent,maintenance_charge,total_rent):
        self.__rent_id=rent_id
        self.__room_id=room_id
        self.__month=month
        self.__base_rent=base_rent
        self.__maintenance_charge=maintenance_charge
        self.__total_rent=total_rent

    @property
    def rent_id(self):
        return self.__rent_id
    
    @property
    def room_id(self):
        return self.__room_id
    
    @property
    def month(self):
        return self.__month

    @property
    def base_rent(self):
        return self.__base_rent

    @property
    def maintenance_charge(self):
        return self.__maintenance_charge  

    @property
    def total_rent(self):
        return self.__total_rent


    @base_rent.setter
    def base_rent(self,base_rent):
        if base_rent<0 and base_rent>3000:
            raise ValueError("Baserent should be positive and more the fixed base amount")
        self.__base_rent=base_rent


    @maintenance_charge.setter
    def maintenance_charge(self,maintenance_charge):
        if maintenance_charge<0:
            raise ValueError("Maintenance charge should be positive")
        self.__maintenance_charge=maintenance_charge