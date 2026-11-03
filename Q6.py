# Q6. Checkout Discount Calculator | Polymorphism - Intermediate
# Demonstrates: method overriding, common interface, input validation, extensibility

class RegularCustomer:
    DISCOUNT = 0.05   # 5 %

    def final_price(self, amount):
        if amount < 0:
            raise ValueError(f"Bill amount cannot be negative. Got: {amount}")
        discount = amount * self.DISCOUNT
        return amount - discount

    def customer_type(self):
        return "Regular"


class PremiumCustomer:
    DISCOUNT = 0.10   # 10 %

    def final_price(self, amount):
        if amount < 0:
            raise ValueError(f"Bill amount cannot be negative. Got: {amount}")
        discount = amount * self.DISCOUNT
        return amount - discount

    def customer_type(self):
        return "Premium"


class VIPCustomer:
    DISCOUNT = 0.20   # 20 %

    def final_price(self, amount):
        if amount < 0:
            raise ValueError(f"Bill amount cannot be negative. Got: {amount}")
        discount = amount * self.DISCOUNT
        return amount - discount

    def customer_type(self):
        return "VIP"


# Extension: Added WITHOUT modifying print_receipt()
class GoldCustomer:
    DISCOUNT = 0.15   # 15 %

    def final_price(self, amount):
        if amount < 0:
            raise ValueError(f"Bill amount cannot be negative. Got: {amount}")
        discount = amount * self.DISCOUNT
        return amount - discount

    def customer_type(self):
        return "Gold"


def print_receipt(customer, amount):
    """
    Works with ANY customer type that implements final_price() and customer_type().
    Polymorphism: the same call customer.final_price(amount) behaves differently
    at runtime depending on which customer object is passed in.
    """
    try:
        price = customer.final_price(amount)
        discount_saved = amount - price
        print(f"  Customer Type  : {customer.customer_type()}")
        print(f"  Original Bill  : Rs. {amount:,.2f}")
        print(f"  Discount       : Rs. {discount_saved:,.2f} ({int(customer.DISCOUNT * 100)}%)")
        print(f"  Final Amount   : Rs. {price:,.2f}")
        print()
    except ValueError as e:
        print(f"  [ERROR] {e}\n")


# ── Test Cases ──────────────────────────────────────────────────────────────
print("=" * 55)
print("  Q6 - Checkout Discount Calculator")
print("=" * 55)

bill = 10_000

customers = [
    RegularCustomer(),
    PremiumCustomer(),
    VIPCustomer(),
    GoldCustomer(),   # extension
]

print(f"\n  Bill Amount: Rs. {bill:,.2f}\n")
print("-" * 55)
for c in customers:
    print_receipt(c, bill)

# Rejected: negative bill
print("[Test] Negative bill amount (-500)")
print_receipt(RegularCustomer(), -500)

print("=" * 55)
