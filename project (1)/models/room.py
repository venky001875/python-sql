class Room:

    def __init__(self,room_id, capacity, type, rent, floor):
        self.__capacity = capacity
        self.__type = type
        self.__rent = rent
        self.__floor = floor
        self.__room_id = room_id

    @property
    def capacity(self):
        return self.__capacity
    
    @property
    def room_id(self):
        return self.__room_id
    @property
    def type(self):
        return self.__type
    
    @property
    def rent(self):
        return self.__rent
    
    @property
    def floor(self):
        return self.__floor

    @capacity.setter
    def capacity(self,new_capacity):
        if new_capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.__capacity = new_capacity
    
    @type.setter
    def type(self,new_type):
        self.__type = new_type

    @room_id.setter
    def room_id(self,room_id):
        self.__type = room_id
        
    @rent.setter
    def rent(self, new_rent):
        if new_rent <= 0:
            raise ValueError("Rent must be positive")
        self.__rent = new_rent
    
    @floor.setter
    def floor(self,new_floor):
        if new_floor < 0:
            raise ValueError("Floor must be positive")
        self.__floor = new_floor
 
    
# R = Room(3,"AC",300,1)
# R.capacity = 8
# print(R.capacity)
# print(R.floor)


