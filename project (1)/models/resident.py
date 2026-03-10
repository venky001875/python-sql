class Tenant:
    def __init__(self,resident_id,full_name,age,gender,mobile_number):
        self.__resident_id = resident_id
        self.__full_name = full_name
        self.__age = age
        self.__gender = gender
        self.__mobile_number = mobile_number
       
    @property
    def resident_id(self):
        return self.__resident_id
    
    @property
    def age(self):
        return self.__age
    
    @property
    def gender(self):
        return self.__gender
    
    @property
    def mobile_number(self):
        return self.__mobile_number
    
    @property
    def full_name(self):
        return self.__full_name


    @full_name.setter
    def full_name(self, name):
        if not name or not name.strip():
            raise ValueError("Full name cannot be empty")
        self.__full_name = name
    @age.setter
    def age(self,age):
        if age<0:
            raise ValueError("Age must be positive")
        self.__age=age

    @gender.setter
    def gender(self,gender):
        self.__gender=gender

    @mobile_number.setter
    def mobile_number(self,mobile_number):
        if len(mobile_number)!=10:
            raise ValueError("Mobile Number should contain 10 digits")
        self.__mobile_number=mobile_number