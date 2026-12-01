class Point:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

class LineSegment:
    def __init__(self, begin: 'Point', end: 'Point') -> None:
        self._begin = begin 
        self._end = end
        
    def slope(self) -> float:
        """
        >>> ln1 = LineSegment(Point(1, 1), Point(3, 2))
        >>> ln1.slope()
        0.5
        >>> ln2 = LineSegment(Point(1, 1), Point(2, 2))
        >>> ln2.slope()
        1.0
        """
        return (self._end.y - self._begin.y) / (self._end.x - self._begin.x)
        
    def length(self) -> float:
        """
        >>> ln1 = LineSegment(Point(1, 0), Point(4, 0))
        >>> ln1.length()
        3.0
        >>> ln2 = LineSegment(Point(0, 0), Point(0, 10))
        >>> ln2.length()
        10.0
        """
        part_1 = (self._end.x - self._begin.x) ** 2
        part_2 = (self._end.y - self._begin.y) ** 2
        return float((part_1 + part_2) ** 0.5)

if __name__ == '__main__':
    segment = LineSegment(Point(1, 1), Point(3, 2))
    print(segment.slope())  # <- 0.5
    print(segment.length()) # <- 2.23606797749979