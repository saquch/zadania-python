
    #Zadanie 6.3


from points import Point

class Rectangle:
    """Klasa reprezentująca prostokąt na płaszczyźnie."""

    def __init__(self, x1, y1, x2, y2):
        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)

    def __str__(self):          # "[(x1, y1), (x2, y2)]"

        return f"[({self.pt1.x}, {self.pt1.y}), ({self.pt2.x}, {self.pt2.y})]"

    def __repr__(self):        # "Rectangle(x1, y1, x2, y2)"
        return f"Rectangle({self.pt1.x}, {self.pt1.y}, {self.pt2.x}, {self.pt2.y})"
    
    def __eq__(self, other):    # obsługa rect1 == rect2
        if isinstance(other, Rectangle):
            return self.pt1 ==other.pt1 and self.pt2== other.pt2
        return False


    def __ne__(self, other):        # obsługa rect1 != rect2
        return not self == other

    def center(self):       # zwraca środek prostokąta (Point)
        x =(self.pt1.x + self.pt2.x)/2
        y = (self.pt1.y + self.pt2.y)/2
        return Point(x, y)


    def area(self):            # pole powierzchni (liczba)
        return (self.pt2.x-self.pt1.x) * (self.pt2.y-self.pt1.y)
    
    def move(self, x, y):       # przesunięcie o (x, y)
        self.pt1.x += x
        self.pt1.y += y
        self.pt2.x += x
        self.pt2.y += y


# Kod testujący moduł.

import unittest

class TestRectangle(unittest.TestCase): 

    def test_rectangle(self):
        r1 =Rectangle(0, 0, 4, 6)
        r2 =Rectangle(1, 1, 3, 3)

        self.assertEqual(str(r1), "[(0, 0), (4, 6)]")
        self.assertEqual(repr(r1), "Rectangle(0, 0, 4, 6)")
        self.assertTrue(r1 == Rectangle(0, 0, 4, 6))
        self.assertTrue(r1 != r2)
        self.assertEqual(r1.center(), Point(2, 3))
        self.assertEqual(r1.area(), 24)

        r1.move(2, 3)
        self.assertEqual(r1, Rectangle(2, 3, 6, 9))


if __name__ == "__main__":
    unittest.main()
