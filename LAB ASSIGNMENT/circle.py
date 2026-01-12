import math
from point import Point

class Circle:
    def __init__(self, center, radius):
        self.center = center
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def circumference(self):
        return 2 * math.pi * self.radius

    def contains(self, point):
        dx = point.x - self.center.x
        dy = point.y - self.center.y
        distance = (dx**2 + dy**2) ** 0.5
        return distance <= self.radius

    def __str__(self):
        return f"Circle(center={self.center}, radius={self.radius})"