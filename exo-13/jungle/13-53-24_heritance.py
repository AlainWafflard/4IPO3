import time

class Resource:
    _qnt = -1
    _name = None

    def __init__(self, position):
        self._position = position

    def __str__(self):
        return f"{self._name} : {self._qnt}"

    @property
    def position(self):
        return self._position

    @property
    def is_full(self):
        return self._qnt > 0

    def decrease(self):
        self._qnt -= 5


class Archaeplastida(Resource):
    _qnt = 30
    _name = "Archaeplastida"

class Water(Resource):
    _qnt = 100
    _name = "Water"


class Fauna:
    _speed = -1
    _catch_distance = 5

    def __init__(self, position, water):
        self._position = position
        self._water = water

    def __str__(self):
        pass

    @property
    def position(self):
        return self._position

    def _walking_to_water(self):
        if self._water.position > self.position:
            # l'eau est à ma droite
            self._position += self._speed
        else:
            # l'eeau est à ma gauche
            self._position -= self._speed


class Predator(Fauna):
    _speed = 5     # vitesse de marche
    __proximity_distance = 50

    def __init__(self, position, water):
        super().__init__(position, water)
        self.__prey = None

    @property
    def prey_caught(self):
        return abs( self.position - self.__prey.position ) <= self._catch_distance

    def set_prey(self, prey_o ):
        self.__prey = prey_o

    def go(self):
        if abs(self.__prey.position - self.position) < self.__proximity_distance:
            # il voit le buffle => il court après le buffle
            status = "hunting"
            if self.__prey.position > self.position :
                #la proie est à ma droite
                self._position += self._speed * 2
            else :
                # la proie est à ma gauche
                self._position -= self._speed * 2
        elif abs( self._water.position - self.position) > self._catch_distance :
            status = "walking"
            # le lion marche vers l'eau
            self._walking_to_water()
        else:
            # le lion est proche de l'eau => il boit
            status = "drinking"
        print( f"predator : {status} {self._position}")


class Prey(Fauna) :
    _speed = 3
    __proximity_distance = 25

    def __init__(self, position, water, archaeplastida):
        super().__init__(position, water)
        self.__archaeplastida = archaeplastida
        self.__predator = None

    @property
    def prey_caught(self):
        return False

    def set_predator(self, predator_o ):
        self.__predator = predator_o

    def go(self):
        # par défaut , la proie s'approche de l'eau
        # si elle voit le prédateur alors elle s'enfuit

        dist_water = abs( self._water.position - self.position)
        has_water = self._water.is_full
        dist_archa = abs( self.__archaeplastida.position - self.position)
        has_archa = self.__archaeplastida.is_full

        if abs( self.__predator.position - self._position ) < self.__proximity_distance :
            # le prédateur est proche => fuite, on court
            if self.__predator.position > self.position:
                # le prédateur est à ma droite
                self._position -= self._speed * 2
            else:
                # le prédateur est à ma gauche
                self._position += self._speed * 2
            status = "escaping"
        elif has_water and has_archa:
            if dist_water < dist_archa :
                if dist_water > self._catch_distance :
                    status = "walking"
                    # le buffle marche vers l'eau
                    self._walking_to_water()
                else:
                    # le buffle est proche de l'eau => il boit
                    status = "drinking"
            else:
                if dist_archa > self._catch_distance :
                    status = "walking"
                    # le buffle marche vers la plante
                    self.__walking_to_archa()
                else:
                    # le buffle est proche de la plante  => il mange
                    status = "eating"
                    self.__archaeplastida.decrease()
        elif has_water and not has_archa:
            if dist_water > self._catch_distance:
                status = "walking"
                # le buffle marche vers l'eau
                self._walking_to_water()
            else:
                # le buffle est proche de l'eau => il boit
                status = "drinking"
                self._water.decrease()
        elif not has_water and has_archa:
            if dist_archa > self._catch_distance:
                status = "walking"
                # le buffle marche vers la plante
                self.__walking_to_archa()
            else:
                # le buffle est proche de la plante  => il mange
                status = "eating"
                self.__archaeplastida.decrease()
        else:
            # il n'y a plus rien
            status = "sleeping"
        print( f"prey : {status} {self._position}")

    def __walking_to_archa(self):
        if self.__archaeplastida.position > self.position:
            # la plante est à ma droite
            self._position += self._speed
        else:
            # la plante est à ma gauche
            self._position -= self._speed


if __name__ == "__main__":
    lac = Water(100)
    plante = Archaeplastida(50)
    lion = Predator(-100, lac)
    buffle = Prey(70, lac, plante)
    lion.set_prey(buffle)
    buffle.set_predator(lion)
    prey_caught = False
    while True:
        for animal in ( lion, buffle ):
            animal.go()
            if animal.prey_caught:
                print("Bon appétit !")
                prey_caught = True
        if prey_caught: break
        for resource in ( lac, plante ):
            print(resource)
        time.sleep(1)

# predator : 10 / prey : quiet 100
# predator : 20 / prey : quiet 100
# …
# predator : 80 / prey : escaping 105
# predator : 90 / prey : escaping 110
# predator : 100 / prey : escaping 115
# predator : 110 / prey : escaping 120
# predator : 120 / predator caught pre
