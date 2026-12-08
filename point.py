class Point2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if isinstance(other, Point2D):
            return Point2D(self.x + other.x, self.y + other.y)
        else:
            return Point2D(self.x + other[0], self.y + other[1])

    def __sub__(self, other):
        if isinstance(other, Point2D):
            return Point2D(self.x - other.x, self.y - other.y)
        else:
            return Point2D(self.x - other[0], self.y - other[1])

    def __mul__(self, other):
        if isinstance(other, Point2D):
            return Point2D(self.x * other.x, self.y * other.y)
        else:
            return Point2D(self.x * other, self.y * other)

    def __truediv__(self, other):
        if isinstance(other, Point2D):
            return Point2D(self.x / other.x, self.y / other.y)
        else:
            return Point2D(self.x / other, self.y / other)

    def __floordiv__(self, other):
        if isinstance(other, Point2D):
            return Point2D(self.x // other.x, self.y // other.y)
        else:
            return Point2D(self.x // other, self.y // other)

    def __abs__(self):
        return self.length_squared()**0.5

    def length_squared(self):
        return self.x ** 2 + self.y ** 2

    def is_integer(self):
        return self.x.is_integer() and self.y.is_integer()

    def __eq__(self, other):
        if isinstance(other, Point2D):
            return self.x == other.x and self.y == other.y
        else:
            return self.x == other[0] and self.y == other[1]

    def __lt__(self, other):
        if isinstance(other, Point2D):
            return self.x < other.x or (self.x == other.x and self.y < other.y)
        return self.x < other[0] or (self.x == other[0] and self.y < other[1])

    def __gt__(self, other):
        if isinstance(other, Point2D):
            return self.x > other.x or (self.x == other.x and self.y > other.y)
        return self.x > other[0] or (self.x == other[0] and self.y > other[1])

    def __le__(self, other):
        return self == other or self < other

    def __ge__(self, other):
        return self == other or self > other

    def __ne__(self, other):
        return self != other

    def int(self):
        return Point2D(int(self.x), int(self.y))

    def __hash__(self):
        return hash((self.x, self.y))

    def __str__(self):
        return str((self.x, self.y))
