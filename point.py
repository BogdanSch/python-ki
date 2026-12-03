class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        
    def __add__(self, other: 'Point') -> 'Point':
        return Point(self.x + other.x, self.y + other.y)
        
    def distance_to(self, other: 'Point') -> float:
        return float(((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5)
    
    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

if __name__ == '__main__':
    p1 = Point(2, 3)
    p2 = Point(5, -1)
    p3 = p1 + p2
    print(p3)  # Point(7, 2)

    print(p1.distance_to(p2))  # afstand tussen p1 en p2