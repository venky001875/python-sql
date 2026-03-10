from models.food import Food
class MessManager:
    def __init__(self):
        self.tenent_food = {} #{1:(5,9),2:(56,78)}
        self.food = []

    def add_food_to_tenant(self, food_id, tenent_id):
        if food_id in self.tenent_food:
            self.tenent_food[food_id].add(tenent_id)
        else:
            self.tenent_food[food_id] = set(tenent_id)

    def remove_food_from_tenant(self,tenent_id):
        for food in self.tenent_food:
            self.tenent_food[food].remove(tenent_id)

    
    def update_food_tenant(self, food_id, tenent_id):
        self.remove_food_from_tenant(tenent_id)
        self.add_food_to_tenant(food_id, tenent_id)


    def add_food(self, id, category, menu, amount):
        new_food = Food(id,menu,category,amount)
        self.food.append(new_food)


    def tenent_food_charge(self,tenent_id):
        for food in self.tenent_food :
            if tenent_id == self.tenent_food[food.food_id]:
                return self.get_food_charge(food.food_id)
    
    def get_food_charge(self, food_id):
        for food in self.food:
            if food.food_id == food_id:
                return food.amount




