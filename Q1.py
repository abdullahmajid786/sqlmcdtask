# Q1. Student Result Manager | Encapsulation - Beginner
# Demonstrates: public, protected, and private attributes with validation

class Student:
    def __init__(self, name):
        self.name = name          # public attribute
        self._marks = None        # protected attribute
        self.__grade = None       # private attribute

    def set_marks(self, marks):
        """Accept only values from 0 to 100."""
        if not (0 <= marks <= 100):
            print(f"  [ERROR] Invalid marks: {marks}. Marks must be between 0 and 100.")
            return
        self._marks = marks
        self.__assign_grade()
        print(f"  [OK] Marks set to {marks} for '{self.name}'.")

    def __assign_grade(self):
        """Private helper to compute grade from marks."""
        if self._marks >= 80:
            self.__grade = 'A'
        elif self._marks >= 60:
            self.__grade = 'B'
        elif self._marks >= 40:
            self.__grade = 'C'
        else:
            self.__grade = 'F'

    def get_marks(self):
        return self._marks

    def get_grade(self):
        return self.__grade

    def display(self):
        print(f"  Student : {self.name}")
        print(f"  Marks   : {self.get_marks()}")
        print(f"  Grade   : {self.get_grade()}")


# ── Test Cases ──────────────────────────────────────────────────────────────
print("=" * 50)
print("  Q1 - Student Result Manager")
print("=" * 50)

# Test Case 1: Valid marks
print("\n[Test 1] Valid marks update (85)")
s1 = Student("Alice")
s1.set_marks(85)
s1.display()

# Test Case 2: Another valid case
print("\n[Test 2] Valid marks update (55)")
s2 = Student("Bob")
s2.set_marks(55)
s2.display()

# Test Case 3: Invalid marks (below range)
print("\n[Test 3] Invalid marks update (-10)")
s1.set_marks(-10)

# Test Case 4: Invalid marks (above range)
print("\n[Test 4] Invalid marks update (110)")
s2.set_marks(110)

# Extension: Attempt direct access to __grade
print("\n[Extension] Attempting direct access to private attribute __grade")
try:
    print(s1.__grade)
except AttributeError as e:
    print(f"  AttributeError: {e}")
    print("  Explanation: Python 'mangles' __grade to _Student__grade,")
    print("  making it inaccessible as s1.__grade from outside the class.")
    print(f"  It can still be accessed (not true security) via: s1._Student__grade = '{s1._Student__grade}'")

print("=" * 50)
