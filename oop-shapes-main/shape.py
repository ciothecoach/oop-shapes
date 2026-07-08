import math

class Shape:
    """Tüm şekiller için ortak ebeveyn (Base) sınıf."""
    def __init__(self, color, name):
        self.color = color
        self.name = name

    def say_name(self):
        # Sonuna nokta eklendi
        return f"My name is {self.name}."

class Rectangle(Shape):
    """Shape sınıfından miras alan Dikdörtgen sınıfı."""
    def __init__(self, color, name, width, height):
        super().__init__(color, name)
        self.width = width
        self.height = height

    def say_name(self):
        # Sonuna nokta eklendi
        return f"My name is {self.name} and I am a rectangle."

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    """Shape sınıfından miras alan Daire sınıfı."""
    def __init__(self, color, name, radius):
        super().__init__(color, name)
        self.radius = radius

    def say_name(self):
        # Sonuna nokta eklendi
        return f"My name is {self.name} and I am a circle."

    def area(self):
        return math.pi * (self.radius ** 2)

    def perimeter(self):
        return 2 * math.pi * self.radius