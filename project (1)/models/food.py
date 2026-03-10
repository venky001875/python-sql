class Food:
    def __init__(self,food_id,menu,category,amount):
        self.__food_id=food_id
        self.__category=category
        self.__menu =menu
        self.__amount=amount

    @property
    def food_id(self):
        return self.__food_id
    
    @property
    def menu(self):
        return self.__menu
    
    @property
    def category(self):
        return self.__category
    
    @property
    def amount(self):
        return self.__amount

    @menu.setter
    def menu(self, value):
        if not value or not value.strip():
            raise ValueError("Menu name cannot be empty")
        self.__menu = value

    @amount.setter
    def amount(self,amount):
        self.__amount=amount


