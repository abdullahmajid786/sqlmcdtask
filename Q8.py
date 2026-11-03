# Q8. Payment Gateway | Abstraction - Intermediate
# Demonstrates: abstract class, abstract methods, validation, extensibility

from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    """Abstract base class -- enforces pay() and refund() in all subclasses."""

    @abstractmethod
    def pay(self, amount):
        pass

    @abstractmethod
    def refund(self, amount):
        pass

    def _validate_amount(self, amount):
        if amount <= 0:
            raise ValueError(f"Transaction amount must be positive. Got: {amount}")


class CardPayment(PaymentMethod):
    def __init__(self, card_number):
        self.card_number = card_number

    def pay(self, amount):
        self._validate_amount(amount)
        masked = "**** **** **** " + str(self.card_number)[-4:]
        print(f"  Payment Method : Card ({masked})")
        print(f"  Transaction    : Payment")
        print(f"  Amount         : Rs. {amount:,.2f}")
        print(f"  Status         : SUCCESS [OK]")

    def refund(self, amount):
        self._validate_amount(amount)
        masked = "**** **** **** " + str(self.card_number)[-4:]
        print(f"  Payment Method : Card ({masked})")
        print(f"  Transaction    : Refund")
        print(f"  Amount         : Rs. {amount:,.2f}")
        print(f"  Status         : REFUNDED [OK]")


class WalletPayment(PaymentMethod):
    def __init__(self, wallet_id):
        self.wallet_id = wallet_id

    def pay(self, amount):
        self._validate_amount(amount)
        print(f"  Payment Method : Wallet (ID: {self.wallet_id})")
        print(f"  Transaction    : Payment")
        print(f"  Amount         : Rs. {amount:,.2f}")
        print(f"  Status         : SUCCESS [OK]")

    def refund(self, amount):
        self._validate_amount(amount)
        print(f"  Payment Method : Wallet (ID: {self.wallet_id})")
        print(f"  Transaction    : Refund")
        print(f"  Amount         : Rs. {amount:,.2f}")
        print(f"  Status         : REFUNDED [OK]")


class BankTransferPayment(PaymentMethod):
    def __init__(self, account_no, bank_name):
        self.account_no = account_no
        self.bank_name = bank_name

    def pay(self, amount):
        self._validate_amount(amount)
        print(f"  Payment Method : Bank Transfer ({self.bank_name})")
        print(f"  Account No.    : {self.account_no}")
        print(f"  Transaction    : Payment")
        print(f"  Amount         : Rs. {amount:,.2f}")
        print(f"  Status         : SUCCESS [OK]")

    def refund(self, amount):
        self._validate_amount(amount)
        print(f"  Payment Method : Bank Transfer ({self.bank_name})")
        print(f"  Account No.    : {self.account_no}")
        print(f"  Transaction    : Refund")
        print(f"  Amount         : Rs. {amount:,.2f}")
        print(f"  Status         : REFUNDED [OK]")


# Extension: New payment method added WITHOUT changing process_transaction()
class UPIPayment(PaymentMethod):
    def __init__(self, upi_id):
        self.upi_id = upi_id

    def pay(self, amount):
        self._validate_amount(amount)
        print(f"  Payment Method : UPI (ID: {self.upi_id})")
        print(f"  Transaction    : Payment")
        print(f"  Amount         : Rs. {amount:,.2f}")
        print(f"  Status         : SUCCESS [OK]")

    def refund(self, amount):
        self._validate_amount(amount)
        print(f"  Payment Method : UPI (ID: {self.upi_id})")
        print(f"  Transaction    : Refund")
        print(f"  Amount         : Rs. {amount:,.2f}")
        print(f"  Status         : REFUNDED [OK]")


def process_transaction(method, amount):
    """
    Works with ANY PaymentMethod subclass.
    Abstraction ensures process_transaction() only knows about the
    PaymentMethod interface -- not the concrete implementation details.
    """
    print()
    try:
        method.pay(amount)
    except ValueError as e:
        print(f"  [ERROR] {e}")


# ── Test Cases ──────────────────────────────────────────────────────────────
print("=" * 55)
print("  Q8 - Payment Gateway")
print("=" * 55)

card    = CardPayment("4111111111111234")
wallet  = WalletPayment("WLT-8821")
bank    = BankTransferPayment("ACC-007799", "HBL Bank")
upi     = UPIPayment("user@upi")          # extension

methods = [card, wallet, bank, upi]

for m in methods:
    process_transaction(m, 2500)
    print()

# Rejected: zero and negative amounts
print("[Test] Invalid amount (0)")
process_transaction(card, 0)

print("\n[Test] Invalid amount (-150)")
process_transaction(wallet, -150)

# Refund demo
print("\n[Refund Demo]")
card.refund(2500)

print("\n[Extension] UPIPayment added without modifying process_transaction().")
print("  process_transaction() depends only on the abstract interface pay().")
print("  Any class inheriting PaymentMethod and implementing pay() + refund()")
print("  is immediately compatible -- this is the Open/Closed Principle in action.")

print("=" * 55)
