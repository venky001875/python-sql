class Electricity:
    def __init__(self, unit_rate: float):
        self.__previous_reading = 0
        self.__current_reading = 0
        self.__unit_rate = unit_rate

    @property
    def unit_rate(self):
        return self.__unit_rate

    @unit_rate.setter
    def unit_rate(self, value):
        if value <= 0:
            raise ValueError("Unit rate must be positive")
        self.__unit_rate = value

    @property
    def previous_reading(self):
        return self.__previous_reading

    @property
    def current_reading(self):
        return self.__current_reading

    @current_reading.setter
    def current_reading(self, value):
        if value < self.__previous_reading:
            raise ValueError("Current reading cannot be less than previous reading")
        self.__current_reading = value

    @previous_reading.setter
    def previous_reading(self, value):
        self.__previous_reading = value

    @property
    def units_consumed(self):
        return self.__current_reading - self.__previous_reading

    @property
    def bill_amount(self):
        return self.units_consumed * self.__unit_rate

    def close_month(self):
        self.__previous_reading = self.__current_reading
