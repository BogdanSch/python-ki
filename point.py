class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        
    def __add__(self, other: 'Point') -> 'Point':
        """
        >>> p = Point(2, 3) + Point(5, -1)
        >>> p.x
        7
        >>> p.y
        2

        >>> p = Point(-1, 4) + Point(3, 2)
        >>> p.x
        2
        >>> p.y
        6
        """
        return Point(self.x + other.x, self.y + other.y)

    def distance_to(self, other: 'Point') -> float:
        """
        >>> Point(0, 0).distance_to(Point(3, 4))
        5.0

        >>> Point(1, 1).distance_to(Point(1, 1))
        0.0
        """
        return float(((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5)

    def __str__(self) -> str:
        """
        >>> str(Point(2, 3))
        '(2, 3)'

        >>> str(Point(-1, 5))
        '(-1, 5)'
        """
        return f"({self.x}, {self.y})"

if __name__ == '__main__':
    p1 = Point(2, 3)
    p2 = Point(5, -1)
    p3 = p1 + p2
    print(p3)  # Point(7, 2)

    print(p1.distance_to(p2))  # afstand tussen p1 en p2