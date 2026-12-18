# Name: Pratik Karmakar
# Roll Number: RU-25-11000
# Unit: 3 | Question: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6-12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number  # protected convention
        self.owner = owner
        self.__balance = float(opening_balance)  # private balance
        self.transaction_history = [f"Account opened with {self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and 6 <= len(account_number) <= 12

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")
        self.__balance += amount
        self.transaction_history.append(f"Deposited {amount:.2f}")
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds. Overdraft is not allowed.")
        self.__balance -= amount
        self.transaction_history.append(f"Withdrew {amount:.2f}")
        return self.__balance

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.transaction_history.append(f"Transferred {amount:.2f} to {other._account_number}")
        other.transaction_history.append(f"Received {amount:.2f} from {self._account_number}")

    def get_balance(self):
        return self.__balance

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    def display(self):
        print(f"Account: {self._account_number} | Owner: {self.owner} | Balance: ₹{self.__balance:.2f}")

def main():
    accounts = {}
    while True:
        print("\nBANK MENU")
        print("1 Create account  2 Deposit  3 Withdraw  4 Transfer")
        print("5 Show account  6 Transaction history  7 Update interest rate  0 Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                number = input("Account number (6-12 digits): ").strip()
                if number in accounts:
                    print("Account already exists.")
                    continue
                owner = input("Account holder name: ").strip()
                balance = float(input("Opening balance: "))
                accounts[number] = BankAccount(number, owner, balance)
                print("Account created.")
            elif choice in {"2", "3", "4", "5", "6"}:
                number = input("Account number: ").strip()
                if number not in accounts:
                    print("Account not found.")
                    continue
                account = accounts[number]
                if choice == "2":
                    print("New balance:", account.deposit(float(input("Amount: "))))
                elif choice == "3":
                    print("New balance:", account.withdraw(float(input("Amount: "))))
                elif choice == "4":
                    target = input("Receiver account number: ").strip()
                    if target not in accounts:
                        print("Receiver account not found.")
                        continue
                    account.transfer(accounts[target], float(input("Amount: ")))
                    print("Transfer successful.")
                elif choice == "5":
                    account.display()
                else:
                    print("\n".join(account.transaction_history))
            elif choice == "7":
                rate = float(input("New annual interest rate (e.g. 0.05 for 5%): "))
                BankAccount.update_interest_rate(rate)
                print("Interest rate updated.")
            elif choice == "0":
                print("Total accounts created:", BankAccount.total_accounts)
                break
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Error:", error)

if __name__ == "__main__":
    main()
