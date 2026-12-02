import tkinter
import math
import random
import time


class TextOutput:
    """ Gère l'affichage textuel. Ne garde aucun Point : les points lui sont fournis à chaque show() """

    def show(self, points):
        """
        on imprime les points en mode texte
        """
        for point in points:
            print(f"Point({point.x},{point.y}) ; distance à l'origine = {point.distance:5.2f}")
        print()


class GraphicalOutput:
    """ Gère l'affichage graphique. Ne garde aucun Point : les points lui sont fournis à chaque show() """

    __COLORS = ['red', 'green', 'blue', 'yellow', 'orange', 'black', 'white', 'magenta', 'cyan']
    __SCALE = 10    # 1 unité de coordonnée = 10 pixels
    __SIZE = 10     # le point est représenté par un carré de 10 pixels de côté

    def __init__(self):
        # Création du widget principal
        self.__win = tkinter.Tk()
        self.__win.title("POINT - graphical output")

        # création des widgets encastrés
        self.__canvas = tkinter.Canvas(self.__win, bg='dark grey', height=400, width=400)
        self.__canvas.pack(side=tkinter.LEFT)

    def show(self, points):
        """
        on imprime les points en mode graphique (tkinter/canvas)
        on efface le canvas et on redessine chaque point à sa (nouvelle) place
        la couleur dépend de la position du point dans la liste reçue
        """
        self.__canvas.delete("all")
        for i, point in enumerate(points):
            x1 = point.x * self.__SCALE
            y1 = point.y * self.__SCALE
            color = self.__COLORS[i % len(self.__COLORS)]
            self.__canvas.create_rectangle(x1, y1, x1 + self.__SIZE, y1 + self.__SIZE,
                                           width=2, fill=color)
        self.__win.update_idletasks()
        self.__win.update()
        time.sleep(1)


class Point:
    """ classe Point : Un point est représenté par son abscisse et son ordonnée """

    def __init__(self, x=0, y=0):
        """
        Constructeur : coordonnées (0, 0) par défaut
        la classe Point ne s'occupe pas de l'affichage, qui est confié à un objet Output
        """
        self.__x = x
        self.__y = y
        self.__distance = -1    # la distance sera calculée "on the fly"

    @property
    def x(self):
        return self.__x

    @property
    def y(self):
        return self.__y

    @property
    def distance(self):
        """
        Méthode "distance" : calcule et renvoie la distance du point avec l’origine (0, 0)
        La distance est calculée seulement quand on en a besoin, et alors une seule fois.
        """
        if self.__distance < 0:
            self.__distance = math.sqrt(self.__x**2 + self.__y**2)
        return self.__distance

    def forward(self):
        """
        on fait avancer le point de "2" (càd 20 pixels) vers la droite
        la distance calculée n'étant plus bonne, on la réinitialise à -1
        """
        self.__x += 2
        self.__distance = -1


#------ Programme principal -------
if __name__ == '__main__':
    o = int(input(" Output ? 1 pour texte, 2 pour graphique "))
    match o:
        case 2:
            output = GraphicalOutput()
        case _:
            output = TextOutput()

    # on crée les points (random)
    point_l = []
    for i in range(5):
        point_l.append(Point(random.randint(0, 10), random.randint(0, 10)))

    # on affiche les points
    output.show(point_l)

    # on fait bouger les points et on réaffiche
    for i in range(10):
        for p in point_l:
            p.forward()
        output.show(point_l)
