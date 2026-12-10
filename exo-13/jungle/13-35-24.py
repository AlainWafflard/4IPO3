import time


class Water :

    def __init__(self, position):
        self.__position = position

    @property
    def position(self):
        return self.__position


class Predator :
    __speed = 5     # vitesse de marche
    __catch_distance = 6
    __proximity_distance = 50

    def __init__(self, position, water):
        self.__position = position
        self.__prey = None
        self.__water = water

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

    # def set_water(self, water_o ):
    #     self.__water = water_o

    def go(self):
        if abs(self.__prey.position - self.position) < self.__proximity_distance:
            # il voit le buffle => il court après le buffle
            status = "hunting"
            if self.__prey.position > self.position :
                #la proie est à ma droite
                self.__position += self.__speed * 2
            else :
                # la proie est à ma gauche
                self.__position -= self.__speed * 2
        elif abs( self.__water.position - self.position) > self.__catch_distance :
            status = "walking"
            # le lion marche vers l'eau
            if self.__water.position > self.position :
                # l'eau est à ma droite
                self.__position += self.__speed
            else :
                # l'eau  est à ma gauche
                self.__position -= self.__speed
        else:
            # le lion est proche de l'eau => il boit
            status = "drinking"
        print( f"predator : {status} {self.__position}")


class Prey :
    __speed = 3
    __proximity_distance = 25
    __catch_distance = 5

    def __init__(self, position, water):
        self.__position = position
        self.__predator = None
        self.__water = water

    def __str__(self):
        pass

    @property
    def position(self):
        return self.__position

    @property
    def prey_caught(self):
        return False

    def set_predator(self, predator_o ):
        self.__predator = predator_o

    # def set_water(self, water_o):
    #     self.__water = water_o

    def go(self):
        # par défaut , la proie s'approche de l'eau
        # si elle voit le prédateur alors elle s'enfuit
        if abs( self.__predator.position - self.__position ) < self.__proximity_distance :
            # le prédateur est proche => fuite, on court
            if self.__predator.position > self.position:
                # le prédateur est à ma droite
                self.__position -= self.__speed * 2
            else:
                # le prédateur est à ma gauche
                self.__position += self.__speed * 2
            status = "escaping"
        elif abs( self.__water.position - self.position) > self.__catch_distance :
            status = "walking"
            # le buffle marche vers l'eau
            if self.__water.position > self.position :
                # l'eau est à ma droite
                self.__position += self.__speed
            else :
                # l'eeau est à ma gauche
                self.__position -= self.__speed
        else:
            # le buffle est proche de l'eau => il boit
            status = "drinking"
        print( f"prey : {status} {self.__position}")


if __name__ == "__main__":
    lac = Water(100)
    lion = Predator(200, lac)
    buffle = Prey(0, lac)
    lion.set_prey(buffle)
    # lion.set_water(lac)
    buffle.set_predator(lion)
    # buffle.set_water(lac)
    prey_caught = False
    while True:
        for animal in ( lion, buffle ):
            animal.go()
            if animal.prey_caught:
                print("Bon appétit !")
                prey_caught = True
        if prey_caught: break
        time.sleep(1)

# predator : 10 / prey : quiet 100
# predator : 20 / prey : quiet 100
# …
# predator : 80 / prey : escaping 105
# predator : 90 / prey : escaping 110
# predator : 100 / prey : escaping 115
# predator : 110 / prey : escaping 120
# predator : 120 / predator caught pre
