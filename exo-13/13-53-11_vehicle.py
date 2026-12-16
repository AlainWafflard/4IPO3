class Vehicle:
    _color = "white"
    _seating_capacity = 4

    def __init__(self, name, max_speed):
        self.__name = name
        self.__max_speed = max_speed

    def __str__(self):
        return f"Name: {self.__name}, Speed: {self.__max_speed}, Color : {self._color}, Seats : {self._seating_capacity}, Tarif : {self._fare()}"

    def _fare(self):
        return self._seating_capacity * 50


class Bus(Vehicle):
    _color = "yellow"
    _seating_capacity = 50

    def _fare(self):
        return super()._fare() * 1.10


modelX = Vehicle("Tesla", 180)
print(modelX)

modelBus = Bus("Volvo", 120)
print(modelBus)



