class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

r1 = Rectangle(4, 5)
r2 = Rectangle(6, 3)

print("Перший прямокутник: ")
print("Площа:", r1.area())
print("Периметр:", r1.perimeter())

print(" ")

print("Другий прямокутник: ")
print("Площа:", r2.area())
print("Периметр:", r2.perimeter())