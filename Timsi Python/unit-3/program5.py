
# Unit 3 - Question 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, name, balance):
        self._acc_no = acc_no
        self.name = name
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit successful")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful")
        else:
            print("Insufficient balance or invalid amount")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer successful")
        else:
            print("Transfer failed")

    def show_balance(self):
        print("Account:", self._acc_no)
        print("Name:", self.name)
        print("Balance:", self.__balance)

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_account(acc_no):
        return str(acc_no).isdigit() and len(str(acc_no)) == 10


accounts = {}

while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        acc = input("Enter 10-digit account number: ")

        if BankAccount.validate_account(acc) and acc not in accounts:
            name = input("Enter name: ")
            balance = float(input("Enter opening balance: "))

            if balance < 0:
                print("Invalid balance")
            else:
                accounts[acc] = BankAccount(acc, name, balance)
                print("Account created")
        else:
            print("Invalid or duplicate account number")

    elif choice in ["2", "3", "5", "6"]:
        acc = input("Enter account number: ")

        if acc not in accounts:
            print("Account not found")
            continue

        if choice == "2":
            amount = float(input("Enter amount: "))
            accounts[acc].deposit(amount)

        elif choice == "3":
            amount = float(input("Enter amount: "))
            accounts[acc].withdraw(amount)

        elif choice == "5":
            accounts[acc].show_balance()

        elif choice == "6":
            print(accounts[acc].history)

    elif choice == "4":
        acc1 = input("Sender account: ")
        acc2 = input("Receiver account: ")

        if acc1 in accounts and acc2 in accounts and acc1 != acc2:
            amount = float(input("Enter amount: "))
            accounts[acc1].transfer(accounts[acc2], amount)
        else:
            print("Invalid accounts")

    elif choice == "7":
        rate = float(input("Enter new interest rate: "))
        if rate >= 0:
            BankAccount.update_interest(rate)
            print("Interest rate updated")
        else:
            print("Invalid rate")

    elif choice == "8":
        print("Total accounts:", BankAccount.total_accounts)
        print("Interest rate:", BankAccount.interest_rate)

    elif choice == "0":
        break

    else:
        print("Invalid choice")
