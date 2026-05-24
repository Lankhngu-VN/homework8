class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def area(self):
        return self.w * self.h

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14 * self.r * self.r

shape_type = input()
params = input().split()

if shape_type == "RECTANGLE":
    w, h = float(params[0]), float(params[1])
    shape = Rectangle(w, h)
else:
    r = float(params[0])
    shape = Circle(r)

print(f"{shape.area():.2f}")