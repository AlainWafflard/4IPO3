# Lac, proie et prédateur
# Priorités : capturé > fuir / poursuivre > boire > marcher vers le lac
# Attributs privés ; seuls les accesseurs utiles sont conservés

import time


class Water:
    __reach_distance = 0  # un animal a rejoint le lac quand il est exactement dessus (pas limité)

    def __init__(self, pos):
        self.__position = pos

    def __eq__(self, other):
        # "égal" signifie : l'animal a rejoint le lac.
        # Water ne connaît aucune autre classe : il suppose seulement que
        # other possède une position (duck typing).
        # Quand Predator.__eq__ ou l'absence de Prey.__eq__ ne répondent pas,
        # Python essaie Water.__eq__ en sens inverse (opérandes réfléchis).
        if not hasattr(other, "position"):
            return NotImplemented
        return abs(self.__position - other.position) <= self.__reach_distance

    @property
    def position(self):
        return self.__position


class Predator:
    __name = "predator"
    __speed = 2  # vitesse de marche "normale"
    __run_speed = 6  # vitesse quand il poursuit sa proie
    __proximity_distance = 50  # distance en dessous de laquelle le prédateur voit la proie
    __catch_distance = 1  # distance en dessous de laquelle il a rejoint la proie

    def __init__(self, pos, water):
        self.__position = pos
        self.__state = "starting"
        self.prey = None
        self.water = water

    def __str__(self):
        return f"{self.__name} : {self.__position} - {self.__state}"

    def __eq__(self, other):
        # "égal" signifie : le prédateur a rejoint la proie.
        # Pour un Water, on laisse Water.__eq__ répondre.
        if not isinstance(other, Prey):
            return NotImplemented
        return abs(self.__position - other.position) <= self.__catch_distance

    @property
    def position(self):
        return self.__position

    @property
    def prey(self):
        return self.__prey

    @prey.setter
    def prey(self, v):
        self.__prey = v

    # @property
    # def water(self):
    #     return self.__water
    #
    # @water.setter
    # def water(self, v):
    #     self.__water = v

    def __move_towards(self, target, step):
        # avance vers target sans jamais la dépasser
        gap = target - self.__position
        step = min(step, abs(gap))
        self.__position += step if gap > 0 else -step

    def go(self):
        if self == self.prey:
            self.__state = "prey caught"
        elif abs(self.prey.position - self.__position) < self.__proximity_distance:
            # le prédateur voit sa proie : il court vers elle
            self.__move_towards(self.prey.position, self.__run_speed)
            self.__state = "chasing the prey"
        elif self == self.water:
            self.__state = "drinking"
        else:
            # le prédateur marche vers le lac
            self.__move_towards(self.water.position, self.__speed)
            self.__state = "walking to the lake"

    def prey_caught(self):
        return self == self.prey


class Prey:
    __name = "prey"
    __speed = 1  # vitesse de marche "normale"
    __flee_speed = 4  # vitesse quand elle fuit le prédateur
    __proximity_distance = 25  # distance en dessous de laquelle la proie voit le prédateur

    def __init__(self, pos, water):
        self.__position = pos
        self.__state = "starting"
        self.predator = None
        self.water = water

    def __str__(self):
        return f"{self.__name} : {self.__position} - {self.__state}"

    @property
    def position(self):
        return self.__position

    @property
    def predator(self):
        return self.__predator

    @predator.setter
    def predator(self, v):
        self.__predator = v

    # @property
    # def water(self):
    #     return self.__water

    # @water.setter
    # def water(self, v):
    #     self.__water = v

    def __move_towards(self, target, step):
        # avance vers target sans jamais la dépasser
        gap = target - self.__position
        step = min(step, abs(gap))
        self.__position += step if gap > 0 else -step

    def go(self):
        # écart signé : positif si la proie est devant le prédateur
        gap = self.__position - self.predator.position
        if self == self.predator:
            # (Python essaie Prey.__eq__, absent, puis Predator.__eq__ en sens inverse)
            self.__state = "I'm proud to be eaten by my predator"
        elif abs(gap) < self.__proximity_distance:
            # la proie voit le prédateur : elle fuit, même si elle avait soif
            self.__position += self.__flee_speed if gap > 0 else -self.__flee_speed
            self.__state = "fleeing"
        elif self == self.water:
            self.__state = "drinking"
        else:
            # la proie marche vers le lac
            self.__move_towards(self.water.position, self.__speed)
            self.__state = "walking to the lake"

    def prey_caught(self):
        return self == self.predator


if __name__ == "__main__":
    # Pour éviter de développer des accessurs, on passe Water à Predator et Prey
    # en argument, à la création de l'objet.
    lac = Water(150)  # position 150
    lion = Predator(0, lac)  # position 0
    buffle = Prey(100, lac)  # position 100
    lion.prey = buffle
    buffle.predator = lion

    animal_l = [lion, buffle]
    while True:
        time.sleep(0.5)
        for animal in animal_l:
            animal.go()
            print(animal)

        if any(animal.prey_caught() for animal in animal_l):
            print("Bon appétit !")
            break
