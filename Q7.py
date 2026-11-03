# Q7. Shape Calculator | Abstraction - Beginner
# Demonstrates: ABC, @abstractmethod, concrete implementations

from abc import ABC, abstractmethod

PI = 3.14159


class Shape(ABC):
    """Abstract base class — cannot be instantiated directly."""

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def display(self):
        print(f"  Shape     : {self.__class__.__name__}")
        print(f"  Area      : {self.area():.4f}")
        print(f"  Perimeter : {self.perimeter():.4f}")


class Circle(Shape):
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Radius must be positive.")
        self.radius = radius

    def area(self):
        return PI * self.radius ** 2

    def perimeter(self):
        return 2 * PI * self.radius


class Rectangle(Shape):
    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive.")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


# ── Test Cases ──────────────────────────────────────────────────────────────
print("=" * 50)
print("  Q7 - Shape Calculator")
print("=" * 50)

# Test 1: Circle with radius 5
print("\n[Test 1] Circle (radius = 5)")
c = Circle(5)
c.display()

# Test 2: Rectangle with width 4 and height 6
print("\n[Test 2] Rectangle (width = 4, height = 6)")
r = Rectangle(4, 6)
r.display()

# Attempt to instantiate abstract class
print("\n[Test 3] Attempting to instantiate Shape directly")
try:
    s = Shape()
except TypeError as e:
    print(f"  TypeError: {e}")
    print()
    print("  Explanation: Shape is declared as an abstract class using ABC.")
    print("  It defines area() and perimeter() with @abstractmethod.")
    print("  Python enforces that any class with unimplemented abstract methods")
    print("  cannot be instantiated. This ensures all concrete subclasses must")
    print("  provide their own implementations -- the core idea of abstraction.")

print("=" * 50)
