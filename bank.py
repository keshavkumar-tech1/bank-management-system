from database import load_data , save_data
import random

class Bank:
    def __init__(self):
        self.data = load_data()

    def create_account(self):

        name = input("Enter your name: ")

        while True:
            password = input("Enter your password: ")

            if len(password) >= 8:
                break

            else:
                print("Password must be at least 8 characters!")

        while True:
            
            try:
                initial_balance = int(input("Enter your initial balance: "))

                if initial_balance >= 1000:
                    break

                else:
                    print("Initial balance must be greater than or equal to 1000")

            except ValueError:
                print("Enter only integers")
                continue    

        account_number = random.randint(100000,999999)

        while str(account_number) in self.data:
            account_number = random.randint(100000,999999)

        self.data[str(account_number)] = {
            "name": name,
            "password": password,
            "balance": initial_balance,
            "transactions": []
        }

        save_data(self.data)
        print("\nAccount created successfully!")
        print(f"Your Account Number: {account_number}")

    def login(self):
        account_number = input("Enter your account number: ")

        if  account_number not in self.data:
            print("Account number not found!")
            return

        password = input("Enter your password: ")
        if password != self.data[account_number]["password"]:
            print("Incorrect password!")
            return

        print("Login successful!")
        return account_number

    def deposit(self, account_number):
        try:
            amount = int(input("Enter the amount to deposit: "))
        except ValueError:
            print("Enter only integers")
            return

        if amount <= 0:
            print("Deposit amount must be greater than 0!")
            return

        self.data[account_number]["balance"] += amount
        self.data[account_number]["transactions"].append(f"Deposited: {amount}")
        save_data(self.data)
        print(f"Deposited {amount} successfully!")

    def withdraw(self, account_number):
        try:
            amount = int(input("Enter the amount to withdraw: "))
        except ValueError:
            print("Enter only integers")
            return
        
        if amount <= 0:
            print("Withdrawal amount must be greater than 0!")
            return

        if self.data[account_number]["balance"] < amount:
            print("Insufficient balance!")
            return

        self.data[account_number]["balance"] -= amount
        self.data[account_number]["transactions"].append(f"Withdrew: {amount}")
        save_data(self.data)
        print(f"Withdrew {amount} successfully!")

    def check_balance(self, account_number):
        balance = self.data[account_number]["balance"]
        print(f"Your current balance is: {balance}")

    def view_transactions(self, account_number):
        transactions = self.data[account_number]["transactions"]

        if not transactions:
            print("No transactions found!")
            return

        print("Transaction History:")
        for transaction in transactions:
                print(transaction)

    def logout(self):
        print("Logged out successfully!")

    def change_password(self, account_number):
        current_password = input("Enter your current password: ")

        if current_password != self.data[account_number]["password"]:
            print("Incorrect password!")
            return

        new_password = input("Enter your new password: ")

        if len(new_password) < 8:
            print("Password must be at least 8 characters!")
            return

        self.data[account_number]["password"] = new_password
        save_data(self.data)
        print("Password changed successfully!")

    def delete_account(self, account_number):
        confirmation = input("Are you sure you want to delete your account? (yes/no): ")

        if confirmation.lower() == "yes":
            del self.data[account_number]
            save_data(self.data)
            print("Account deleted successfully!")
            return True

        else:
            print("Account deletion canceled.")
            return False