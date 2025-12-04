import getpass  

class Account:
    def __init__(self, account_number, pin, balance=0):
        self.account_number = account_number
        self.__pin = pin
        self.__balance = balance
        self.filename = f"{account_number}.txt"

    def validate_pin(self, entered_pin):
        return self.__pin == entered_pin

    def check_balance(self):
        return self.__balance

    def save_transaction(self, message):
        with open(self.filename, "a") as file:
            file.write(message + "\n")

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.save_transaction(f"Deposited: ${amount}")
            print(f"Successfully deposited ${amount}.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.save_transaction(f"Withdrew: ${amount}")
            print(f"Successfully withdrew ${amount}.")
        else:
            print("Insufficient funds or invalid amount.")

    def print_history(self):
        print("\n--- Transaction History ---")
        try:
            with open(self.filename, "r") as file:
                print(file.read())
        except FileNotFoundError:
            print("No history found.")
        print("---------------------------")

class ATM:
    def __init__(self):
        self.accounts = {
            "ACE79378432": Account("ACE79378432", 4259, 1000),
            "ABC73857295": Account("ABC73857295", 5214, 500)
        }

    def start(self):
        print("Welcome to the Python ATM")
        acc_num = input("Enter Account Number: ")

        if acc_num in self.accounts:
            acc = self.accounts[acc_num]
            
            
            try:
                pin_input = getpass.getpass("Enter PIN: ") 
                pin = int(pin_input)
            except ValueError:
                print("Invalid PIN format.")
                return
            

            if acc.validate_pin(pin):
                self.menu(acc)
            else:
                print("Wrong PIN.")
        else:
            print("Account not found.")

    def menu(self, account):
        while True:
            print("\n1. Balance | 2. Deposit | 3. Withdraw | 4. History | 5. Exit")
            choice = input("Choose an option: ")

            if choice == '1':
                print(f"Current Balance: ${account.check_balance()}")
            elif choice == '2':
                amt = float(input("Enter deposit amount: "))
                account.deposit(amt)
            elif choice == '3':
                amt = float(input("Enter withdraw amount: "))
                account.withdraw(amt)
            elif choice == '4':
                account.print_history()
            elif choice == '5':
                print("Thank you for using the ATM.")
                break
            else:
                print("Invalid option.")

if __name__ == "__main__":
    my_atm = ATM()
    my_atm.start()