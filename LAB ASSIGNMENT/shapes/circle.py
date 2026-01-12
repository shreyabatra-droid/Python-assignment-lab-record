class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


from .rectangle import Rectangle   # relative import

def rectangle_area_demo():
    r = Rectangle(4, 5)
    return r.area()