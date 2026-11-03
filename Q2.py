# Q2. Secure Bank Account | Encapsulation - Intermediate
# Demonstrates: private attributes, PIN validation, and input guards

class BankAccount:
    def __init__(self, holder_name, initial_balance, pin):
        self.holder_name = holder_name   # public
        self.__balance = initial_balance  # private
        self.__pin = pin                  # private

    def __verify_pin(self, pin):
        return self.__pin == pin

    def deposit(self, amount):
        """Reject zero or negative deposits."""
        if amount <= 0:
            print(f"  [ERROR] Deposit amount must be positive. Got: {amount}")
            return
        self.__balance += amount
        print(f"  [OK] Deposited Rs. {amount:,.2f}. New balance: Rs. {self.__balance:,.2f}")

    def withdraw(self, amount, pin):
        """Reject wrong PIN, insufficient funds, or invalid amounts."""
        if not self.__verify_pin(pin):
            print("  [ERROR] Incorrect PIN. Withdrawal denied.")
            return
        if amount <= 0:
            print(f"  [ERROR] Withdrawal amount must be positive. Got: {amount}")
            return
        if amount > self.__balance:
            print(f"  [ERROR] Insufficient funds. Balance: Rs. {self.__balance:,.2f}, Requested: Rs. {amount:,.2f}")
            return
        self.__balance -= amount
        print(f"  [OK] Withdrawn Rs. {amount:,.2f}. Remaining balance: Rs. {self.__balance:,.2f}")

    def get_balance(self, pin):
        """Return balance only with correct PIN."""
        if not self.__verify_pin(pin):
            print("  [ERROR] Incorrect PIN. Cannot display balance.")
            return None
        print(f"  [OK] Current balance: Rs. {self.__balance:,.2f}")
        return self.__balance


# ── Test Cases ──────────────────────────────────────────────────────────────
print("=" * 55)
print("  Q2 - Secure Bank Account")
print("=" * 55)

acc1 = BankAccount("Charlie", 5000, 1234)
acc2 = BankAccount("Diana", 2000, 9999)

# Test 1: Successful deposit
print("\n[Test 1] Successful deposit of Rs. 3,000")
acc1.deposit(3000)

# Test 2: Successful withdrawal
print("\n[Test 2] Successful withdrawal of Rs. 2,000 (correct PIN)")
acc1.withdraw(2000, 1234)

# Test 3: Rejected — incorrect PIN
print("\n[Test 3] Withdrawal with wrong PIN")
acc1.withdraw(500, 0000)

# Test 4: Rejected — negative deposit
print("\n[Test 4] Deposit of negative amount -500")
acc2.deposit(-500)

# Test 5: Rejected — withdrawal exceeds balance
print("\n[Test 5] Withdrawal exceeding balance")
acc2.withdraw(9000, 9999)

# Balance check
print("\n[Test 6] Balance enquiry")
acc1.get_balance(1234)
acc2.get_balance(9999)

# Extension: Why double underscores don't provide TRUE security
print("\n[Extension] Bypassing name mangling")
print(f"  acc1.__balance  -> raises AttributeError (expected)")
try:
    print(acc1.__balance)
except AttributeError as e:
    print(f"  AttributeError: {e}")
print(f"  acc1._BankAccount__balance -> {acc1._BankAccount__balance}")
print()
print("  Explanation: Python name-mangles __balance to _BankAccount__balance.")
print("  It is still accessible from outside the class using the mangled name.")
print("  Double underscores are a naming convention, NOT true encryption or")
print("  access control. Anyone who knows the mangled name can read or modify")
print("  the value — there is no compiler-enforced private access in Python.")

print("=" * 55)
