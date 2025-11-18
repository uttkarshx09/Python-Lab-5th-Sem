import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

class Triangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

class Trapezium:
    def __init__(self, a, b, height):
        self.a = a
        self.b = b
        self.height = height

    def area(self):
        return 0.5 * (self.a + self.b) * self.height

class Ellipse:
    def __init__(self, a, b):
        self.a = a  
        self.b = b  

    def area(self):
        return math.pi * self.a * self.b

class Pentagon:
    def __init__(self, side):
        self.side = side

    def area(self):
        return (1/4) * math.sqrt(5 * (5 + 2 * math.sqrt(5))) * self.side ** 2

class Hexagon:
    def __init__(self, side):
        self.side = side

    def area(self):
        return (3 * math.sqrt(3) / 2) * self.side ** 2

class Cube:
    def __init__(self, side):
        self.side = side

    def surface_area(self):
        return 6 * self.side ** 2

class Cuboid:
    def __init__(self, length, breadth, height):
        self.length = length
        self.breadth = breadth
        self.height = height

    def surface_area(self):
        return 2 * (self.length * self.breadth + self.breadth * self.height + self.height * self.length)

class Cylinder:
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height

    def surface_area(self):
        return 2 * math.pi * self.radius * (self.height + self.radius)


def main():
    print("Select the shape to calculate area/surface area:")
    print("1. Circle")
    print("2. Rectangle")
    print("3. Triangle")
    print("4. Square")
    print("5. Trapezium")
    print("6. Ellipse")
    print("7. Pentagon")
    print("8. Hexagon")
    print("9. Cube (Surface Area)")
    print("10. Cuboid (Surface Area)")
    print("11. Cylinder (Surface Area)")

    choice = int(input("Enter choice (1-11): "))

    if choice == 1:
        r = float(input("Enter radius: "))
        shape = Circle(r)
        print(f"Area of Circle: {shape.area():.2f}")

    elif choice == 2:
        l = float(input("Enter length: "))
        b = float(input("Enter breadth: "))
        shape = Rectangle(l, b)
        print(f"Area of Rectangle: {shape.area():.2f}")

    elif choice == 3:
        base = float(input("Enter base: "))
        height = float(input("Enter height: "))
        shape = Triangle(base, height)
        print(f"Area of Triangle: {shape.area():.2f}")

    elif choice == 4:
        side = float(input("Enter side: "))
        shape = Square(side)
        print(f"Area of Square: {shape.area():.2f}")

    elif choice == 5:
        a = float(input("Enter length of first parallel side (a): "))
        b = float(input("Enter length of second parallel side (b): "))
        h = float(input("Enter height: "))
        shape = Trapezium(a, b, h)
        print(f"Area of Trapezium: {shape.area():.2f}")

    elif choice == 6:
        a = float(input("Enter semi-major axis (a): "))
        b = float(input("Enter semi-minor axis (b): "))
        shape = Ellipse(a, b)
        print(f"Area of Ellipse: {shape.area():.2f}")

    elif choice == 7:
        side = float(input("Enter side length: "))
        shape = Pentagon(side)
        print(f"Area of Pentagon: {shape.area():.2f}")

    elif choice == 8:
        side = float(input("Enter side length: "))
        shape = Hexagon(side)
        print(f"Area of Hexagon: {shape.area():.2f}")

    elif choice == 9:
        side = float(input("Enter side length: "))
        shape = Cube(side)
        print(f"Surface Area of Cube: {shape.surface_area():.2f}")

    elif choice == 10:
        l = float(input("Enter length: "))
        b = float(input("Enter breadth: "))
        h = float(input("Enter height: "))
        shape = Cuboid(l, b, h)
        print(f"Surface Area of Cuboid: {shape.surface_area():.2f}")

    elif choice == 11:
        r = float(input("Enter radius: "))
        h = float(input("Enter height: "))
        shape = Cylinder(r, h)
        print(f"Surface Area of Cylinder: {shape.surface_area():.2f}")

    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()
