import math
class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def magnitude(self):
        return math.sqrt(self.x**2+self.y**2)
    def angle(self):
        return math.atan2(self.y,self.x)
    def __add__(self, other):
        return Vector2D(
            self.x+other.x,self.y+other.y)
    def __sub__(self, other):
        return Vector2D(
            self.x-other.x,self.y-other.y)
