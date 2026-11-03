# Q3. Employee Roles | Inheritance - Beginner
# Demonstrates: parent class, child classes, super(), method overriding

class Employee:
    """Base class storing common employee attributes."""

    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def display_details(self):
        print(f"  Name        : {self.name}")
        print(f"  Employee ID : {self.emp_id}")


class Developer(Employee):
    """Child class with an additional programming language attribute."""

    def __init__(self, name, emp_id, language):
        super().__init__(name, emp_id)   # initialize inherited attributes
        self.language = language

    def display_details(self):
        super().display_details()        # reuse parent implementation
        print(f"  Role        : Developer")
        print(f"  Language    : {self.language}")


class Manager(Employee):
    """Child class with an additional team size attribute."""

    def __init__(self, name, emp_id, team_size):
        super().__init__(name, emp_id)
        self.team_size = team_size

    def display_details(self):
        super().display_details()
        print(f"  Role        : Manager")
        print(f"  Team Size   : {self.team_size} members")


# ── Test Cases ──────────────────────────────────────────────────────────────
print("=" * 50)
print("  Q3 - Employee Roles")
print("=" * 50)

dev = Developer("Eve", "EMP-101", "Python")
mgr = Manager("Frank", "EMP-202", 8)

print("\n[Developer]")
dev.display_details()

print("\n[Manager]")
mgr.display_details()

print("=" * 50)
