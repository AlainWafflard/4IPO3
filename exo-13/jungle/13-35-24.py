import time


class Water :

    def __init__(self, position):
        self.__position = position


class Predator :
    __speed = 10
    __catch_distance = 5

    def __init__(self, position):
        self.__position = position
        self.__prey = None

    def __str__(self):
        pass

    @property
    def position(self):
        return self.__position

    @property
    def prey_caught(self):
        return abs( self.position - self.__prey.position ) <= self.__catch_distance

    def set_prey(self, prey_o ):
        self.__prey = prey_o

    def set_water(self, water_o ):
        self.__water = water_o

    def go(self):
        # par défaut , le lion s'approche de l'eau
        # si il voit le buffle alors in court après le buffle
        if self.__prey.position > self.position :
            #la proie est à ma droite
            self.__position += self.__speed
        else :
            # la proie est à ma gauche
            self.__position -= self.__speed
        print( f"predator : {self.__position}")


class Prey :
    __speed = 5
    __proximity_distance = 25

    def __init__(self, position):
        self.__position = position
        self.__predator = None

    def __str__(self):
        pass

    @property
    def position(self):
        return self.__position

    def set_predator(self, predator_o ):
        self.__predator = predator_o

    def set_water(self, water_o):
        self.__water = water_o

    def go(self):
        # par défaut , la proie s'approche de l'eau
        # si elle voit le prédateur alors elle s'enfuit
        if abs( self.__predator.position - self.__position ) < self.__proximity_distance :
            # le prédateur est proche => fuite
            if self.__predator.position > self.position:
                # le prédateur est à ma droite
                self.__position -= self.__speed
            else:
                # le prédateur est à ma gauche
                self.__position += self.__speed
            status = "escaping"
        else :
            # le prédateur est loin  => tranquille
            status = "quiet"
        print( f"prey : {status} {self.__position}")


if __name__ == "__main__":
    lion = Predator(150)
    buffle = Prey(100)
    lac = Water(150)
    lion.set_prey(buffle)
    lion.set_water(lac)
    buffle.set_predator(lion)
    buffle.set_water(lac)
    while True:
        lion.go()
        buffle.go()
        if lion.prey_caught:
            print("Bon appétit !")
            break
        time.sleep(1)

# predator : 10 / prey : quiet 100
# predator : 20 / prey : quiet 100
# …
# predator : 80 / prey : escaping 105
# predator : 90 / prey : escaping 110
# predator : 100 / prey : escaping 115
# predator : 110 / prey : escaping 120
# predator : 120 / predator caught pre
