
from db.dbmanager import cursor,conn
class RoomManager:
    def __init__(self):
        self.rooms = [] #[Room(1,4,"ac",1000,0)]
        self.tenents_roomid = {} #{1:(tenentids),2:(tenentids)}

    def add_room(self,capacity,type,rent,floor,roomno):
        #new_room = Room(capacity,type,rent,floor,roomno) #todo id
        cursor.execute(f"insert into rooms(capacity, floor_no, type, rent,roomno)values({capacity},{floor},'{type}',{rent},{roomno})")
        conn.commit()
        

    def remove_room(self, roomno): 
        #self.rooms = [room for room in self.rooms if room.roomno != id]

        cursor.execute(f"DELETE FROM rooms WHERE roomno = {roomno}")
        conn.commit()

    
    def update_room(self,id,attr_name,new_value):
        for room in self.rooms:
            if id == room.room_id:
                setattr(room, attr_name, new_value)
                return 

    def room_vacancy(self, id = None):
        if id == None:
            vacancy = {}
            for room in self.rooms:
                capacity = room.capacity
                if room.room_id in self.tenents_roomid:
                    occupied = len(self.tenents_roomid[room.room_id])
                    vacancy[room.room_id] = capacity - occupied
                else: 
                    vacancy[room.room_id] = capacity
            return vacancy

        else:
            for room in self.rooms:
                if id == room.room_id:
                    capacity = room.capacity
                    occupied = len(self.tenents_roomid[id])
                    return capacity - occupied


        
    def tenent_admission(self,room_id,tenent_id):
        if room_id in self.tenents_roomid:
            self.tenents_roomid[room_id].add(tenent_id)


    def get_tenent_rent(self,tenent_id):
        for room in self.tenents_roomid:
            if tenent_id in self.tenents_roomid[room.room_id]:
                return self.get_room_rent(room.room_id)
            
    def get_room_rent(self, room_id):
        for room in self.rooms:
            if room.room_id == room_id:
                return room.rent
        



