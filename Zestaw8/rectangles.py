
from points import Point


class Rectangle:
    """Klasa reprezentująca prostokąty na płaszczyźnie."""

    def __init__(self, x1, y1, x2, y2):
        # Chcemy, aby x1 < x2, y1 < y2.
        if x1 >= x2 or y1 >= y2:
            raise ValueError("niepoprawne współrzędne")
        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)

    @classmethod
    def from_points(cls, points):
        pt1,pt2 = points
        return cls(pt1.x, pt1.y, pt2.x, pt2.y)


        
    def __str__(self):          # "[(x1, y1), (x2, y2)]"
        return f"[({self.pt1.x}, {self.pt1.y}), ({self.pt2.x}, {self.pt2.y})]"

    def __repr__(self):         # "Rectangle(x1, y1, x2, y2)"
             return f"Rectangle({self.pt1.x}, {self.pt1.y}, {self.pt2.x}, {self.pt2.y})"

    def __eq__(self, other):    # obsługa rect1 == rect2
        if isinstance(other, Rectangle):
            return self.pt1 ==other.pt1 and self.pt2== other.pt2
        return False


    def __ne__(self, other):        # obsługa rect1 != rect2
        return not self == other

    def center(self):           # zwraca środek prostokąta
        x =(self.pt1.x + self.pt2.x)/2
        y = (self.pt1.y + self.pt2.y)/2
        return Point(x, y)
    
    @property
    def top(self):
        return self.pt2.y

    @property
    def left(self):
        return self.pt1.x

    @property
    def bottom(self):
        return self.pt1.y

    @property
    def right(self):
        return self.pt2.x

    @property
    def width(self):
        return self.pt2.x - self.pt1.x

    @property
    def height(self):
        return self.pt2.y - self.pt1.y

    @property
    def topleft(self):
        return Point(self.pt1.x,self.pt2.y)

    @property
    def bottomleft(self):
        return Point(self.pt1.x,self.pt1.y)

    @property
    def topright(self):
        return Point(self.pt2.x,self.pt2.y)

    @property
    def bottomright(self):
        return Point(self.pt2.x,self.pt1.y)


    
    def area(self):             # pole powierzchni
        return (self.pt2.x-self.pt1.x) * (self.pt2.y-self.pt1.y)

    def move(self, x, y):       # przesunięcie o (x, y)
        self.pt1.x += x
        self.pt1.y += y
        self.pt2.x += x
        self.pt2.y += y


    def intersection(self, other):  # część wspólna prostokątów
        x1 = max(self.pt1.x,other.pt1.x)
        y1 = max(self.pt1.y,other.pt1.y)
        x2 = min(self.pt2.x,other.pt2.x)
        y2 = min(self.pt2.y,other.pt2.y)
        if x1 >= x2 or y1 >= y2:
            raise ValueError("prostokąty nie mają części wspólnej")
        return Rectangle(x1, y1, x2, y2)



    def cover(self, other):     # prostąkąt nakrywający oba
        x1 = min(self.pt1.x,other.pt1.x)
        y1 = min(self.pt1.y,other.pt1.y)
        x2 = max(self.pt2.x,other.pt2.x)
        y2 = max(self.pt2.y,other.pt2.y)
        return Rectangle(x1, y1, x2, y2)

    

    def make4(self):         # zwraca krotkę czterech mniejszych
        s = self.center()
        r1 = Rectangle(self.pt1.x, self.pt1.y, s.x, s.y) #lewy dolny
        r2 = Rectangle(s.x, self.pt1.y, self.pt2.x, s.y) #prawy dolny
        r3 = Rectangle(self.pt1.x, s.y, s.x, self.pt2.y) #lewy gorny
        r4 = Rectangle(s.x, s.y, self.pt2.x, self.pt2.y) #prawy górny
        return (r1, r2, r3, r4)




# A-------B   po podziale  A---+---B
# |       |                |   |   |
# |       |                +---+---+
# |       |                |   |   |
# D-------C                D---+---C

# Kod testujący moduł.

