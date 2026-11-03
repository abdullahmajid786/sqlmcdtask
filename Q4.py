# Q4. Vehicle Rental System | Inheritance - Intermediate
# Demonstrates: base class, derived classes, super(), rental calculation override

class Vehicle:
    """Base class for all rentable vehicles."""

    def __init__(self, brand, model, daily_rate):
        self.brand = brand
        self.model = model
        self.daily_rate = daily_rate

    def calculate_rent(self, days):
        """Calculate base rental cost; subclasses call this via super()."""
        if days <= 0:
            raise ValueError(f"Rental duration must be at least 1 day. Got: {days}")
        return self.daily_rate * days

    def display_info(self):
        print(f"  Vehicle  : {self.brand} {self.model}")
        print(f"  Rate/day : Rs. {self.daily_rate:,.2f}")


class Car(Vehicle):
    """Adds a fixed Rs. 1,000 insurance fee per rental."""

    INSURANCE_FEE = 1000

    def __init__(self, brand, model, daily_rate):
        super().__init__(brand, model, daily_rate)

    def calculate_rent(self, days):
        base = super().calculate_rent(days)   # reuse parent logic
        total = base + self.INSURANCE_FEE
        print(f"\n  [Car Rental]")
        self.display_info()
        print(f"  Days     : {days}")
        print(f"  Base Rent: Rs. {base:,.2f}")
        print(f"  Insurance: Rs. {self.INSURANCE_FEE:,.2f}")
        print(f"  Total    : Rs. {total:,.2f}")
        return total


class Bike(Vehicle):
    """Applies a 10% discount to the base rental amount."""

    DISCOUNT_RATE = 0.10

    def __init__(self, brand, model, daily_rate):
        super().__init__(brand, model, daily_rate)

    def calculate_rent(self, days):
        base = super().calculate_rent(days)
        discount = base * self.DISCOUNT_RATE
        total = base - discount
        print(f"\n  [Bike Rental]")
        self.display_info()
        print(f"  Days     : {days}")
        print(f"  Base Rent: Rs. {base:,.2f}")
        print(f"  Discount : Rs. {discount:,.2f} (10%)")
        print(f"  Total    : Rs. {total:,.2f}")
        return total


# ── Test Cases ──────────────────────────────────────────────────────────────
print("=" * 50)
print("  Q4 - Vehicle Rental System")
print("=" * 50)

car = Car("Toyota", "Corolla", 3000)
bike = Bike("Honda", "CBR300R", 1200)

# Test 1: 3-day car rental
car.calculate_rent(3)

# Test 2: 3-day bike rental
bike.calculate_rent(3)

# Test 3: Invalid duration
print("\n[Test 3] Invalid rental duration (0 days)")
try:
    car.calculate_rent(0)
except ValueError as e:
    print(f"  ValueError: {e}")

print("\n[Test 4] Invalid rental duration (-2 days)")
try:
    bike.calculate_rent(-2)
except ValueError as e:
    print(f"  ValueError: {e}")

print("=" * 50)
