# deux classes indépendantes
# on constate déjà des similitudes entre les deux classes
# variables privées
import time


class Predator:
    __speed = 10
    __catch_distance = 1  # distance en dessous de laquelle le prédateur a rejoint la proie

    def __init__(self, pos):
        self.__position = pos
        self.prey = None

    def __str__(self):
        caught = f" - predator caught prey at position {self.position}" if self.prey_caught() else ""
        return f"predator : {self.position} {caught}"

    def __eq__(self, other):
        # "égal" signifie : le prédateur a rejoint la proie (même endroit, à la
        # distance de capture près). Seul Predator connaît cette distance.
        if not isinstance(other, Prey):
            return NotImplemented
        return abs(self.position - other.position) <= self.__catch_distance

    @property
    def position(self):
        return self.__position

    @property
    def prey(self):
        return self.__prey

    @prey.setter
    def prey(self, v):
        self.__prey = v

    def go(self):
        # le prédateur voit sa proie de loin et
        # s'en approche de 10 à chaque itération
        if self.prey.position - self.position > 0:
            self.__position += self.__speed
        else:
            self.__position -= self.__speed

    def prey_caught(self):
        # retourne True si le prédateur a rejoint la proie
        return self == self.prey


class Prey:
    __speed = 5  # vitesse de marche "normale"
    __proximity_distance = 20  # distance en dessous de laquelle la proie sent le prédateur

    def __init__(self, pos):
        self.__position = pos
        self.__predator = None

    def __str__(self):
        caught = f" - prey : I'm proud to be eaten by my predator at position {self.position}" if self.prey_caught() else ""
        return f"prey : {self.position} {caught}"

    @property
    def position(self):
        return self.__position

    @property
    def predator(self):
        return self.__predator

    @predator.setter
    def predator(self, v):
        self.__predator = v

    def go(self):
        # écart signé : positif si la proie est devant le prédateur
        gap = self.position - self.predator.position
        # la proie voit son prédateur ... quand il est trop tard
        # (self == self.predator : Python essaie Prey.__eq__, absent, puis
        # Predator.__eq__ en sens inverse)
        if self == self.predator:
            # la proie est capturée
            pass
        elif abs(gap) <= self.__proximity_distance:
            # la proie ne voit le prédateur que quand celui-ci est à moins de 20
            # la proie se met alors à fuir dans la direction opposée
            if gap > 0:
                self.__position += self.__speed
            else:
                self.__position -= self.__speed
        else:
            # tranquille, le prédateur est loin
            pass

    def prey_caught(self):
        # afin de pouvoir uniformiser les deux classes Prey et Predator
        # et les utiliser dans une boucle sur une liste
        return self == self.predator
        # return False


if __name__ == "__main__":
    lion = Predator(0)  # position 0
    buffle = Prey(100)  # position 100
    lion.prey = buffle
    buffle.predator = lion

    animal_l = [lion, buffle]
    while True:
        time.sleep(0.5)
        # chaque animal bouge
        for animal in animal_l:
            animal.go()
            print(animal)

        # si un animal est attrapé, on arrête le programme
        if any(animal.prey_caught() for animal in animal_l):
            print("Bon appétit !")
            break
