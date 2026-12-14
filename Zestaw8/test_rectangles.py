import pytest
from points import Point
from rectangles import Rectangle

def test_rectangle_zestaw7():

        r1 =Rectangle(0, 0, 4, 6)
        r2 =Rectangle(1, 1, 3, 3)

        assert str(r1) == "[(0, 0), (4, 6)]"
        assert repr(r1) == "Rectangle(0, 0, 4, 6)"
        assert r1 == Rectangle(0, 0, 4, 6)
        assert r1 != r2
        assert r1.center() ==Point(2, 3)
        assert r1.area()== 24

        assert r1.intersection(r2)== Rectangle(1, 1, 3, 3)
        assert r1.cover(r2)== Rectangle(0, 0, 4, 6)
        assert r1.make4() == (
            Rectangle(0, 0, 2, 3),
            Rectangle(2, 0, 4, 3),
            Rectangle(0, 3, 2, 6),
            Rectangle(2, 3, 4, 6)
        )

        with pytest.raises(ValueError):
            Rectangle(4, 6, 0, 0)
        with pytest.raises(ValueError):
            r1.intersection(Rectangle(10, 10, 12, 12))

        
        r1.move(2, 3)
        assert r1== Rectangle(2, 3, 6, 9)


def test_rectangle_zestaw8():
    r = Rectangle.from_points((Point(1, 2), Point(5, 8)))
    assert r == Rectangle(1, 2, 5, 8)
    assert (r.top, r.bottom, r.left, r.right) == (8, 2, 1, 5)
    assert (r.width, r.height) == (4, 6)
    assert r.topleft == Point(1, 8)
    assert r.bottomleft == Point(1, 2)
    assert r.topright == Point(5, 8)
    assert r.bottomright == Point(5, 2)

    with pytest.raises(AttributeError):
        r.top = 10



