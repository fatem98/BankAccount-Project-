
class BankAccount:

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self.balance = balance
        self._history = []

    # Balance Getter
    @property
    def balance(self):
        return self._balance

    # Balance Setter
    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

        self._balance = value

    # History Property
    @property
    def history(self):
        return self._history.copy()

    # Deposit
    def deposit(self, amount):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    # Withdraw
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if self.balance < amount:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    # Close Account
    def close_account(self):
        self.is_active = False

    # Magic Methods
    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount('{self.owner}', {self.balance})"

    # Comparison Operators
    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    def __gt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance > other.balance

    # Addition
    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = self.owner + " & " + other.owner
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    # In-place Addition
    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    # Type Conversion
    def __float__(self):
        return float(self.balance)

    # Boolean Evaluation
    def __bool__(self):
        return self.is_active and self.balance > 0


# Main Function
def main():

    # 1. Create Account
    account = BankAccount("Ali", 5000)
    print(account)

    # 2. Deposit and Withdraw
    account.deposit(2000)
    account.withdraw(1000)

    print("History:", account.history)
    print("Number of transactions:", len(account))

    # Access transaction by index
    print("First transaction:", account[0])

    # 3. Test Negative Balance
    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)

    # 4. Create Second Account
    acc2 = BankAccount("Reza", 3000)

    # 5. Comparison
    print("Accounts are equal:", account == acc2)
    print("First account is greater:", account > acc2)

    # 6. Addition
    acc3 = account + acc2
    print("Combined account:", acc3)

    # 7. In-place Addition
    account += 1000
    print("After adding 1000:", account)

    # 8. Close Account
    account.close_account()

    try:
        account.deposit(500)
    except ValueError as error:
        print("Error:", error)

    # 9. Float Conversion
    print("Account balance:", float(account))

    # 10. Boolean Evaluation
    if account:
        print("Account is active and has balance.")
    else:
        print("Account is inactive or has no balance.")


if __name__ == "__main__":
    main()
