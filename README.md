# 🏦 Bank Management System

A command-line banking simulation built with Python. Users can create demo accounts, log in, and perform basic banking operations. Account records are saved locally in a JSON file.

## 🚀 Features

- 📝 **Create an account**
  - Enter a name, password, and opening balance.
  - Opening balance must be at least 1000.
  - The app generates a six-digit account number.
  - Passwords must be at least 8 characters long.

- 🔐 **Log in**
  - Access an account using its account number and password.

- 💸 **Manage transactions**
  - Deposit money and withdraw from the account.
  - Rejects non-positive amounts and withdrawals larger than the available balance.
  - Records deposits and withdrawals in the transaction history.

- 📊 **View account information**
  - Check the current balance.
  - View transaction history.

- ⚙️ **Manage an account**
  - Change the account password.
  - Delete the account or log out.

## 🛠️ Built With

- **Python 3**
- `json` — local account data storage
- `random` — account number generation

The project uses Python’s standard library; no third-party packages are required.

## 📂 Project Structure

```text
bank-management-system/
├── main.py       # Application menus and main loop
├── bank.py       # Account and transaction operations
├── database.py   # Loads and saves JSON data
├── .gitignore    # Excludes local data and generated files
└── data.json     # Local account data; not uploaded to GitHub
```

`data.json` is created or updated locally when account data is saved. If it does not exist, the app starts with no accounts.

## ⚙️ Run the Project

```bash
git clone https://github.com/keshavkumar-tech1/bank-management-system.git
cd bank-management-system
python main.py
```

On Windows, use `py main.py` if `python main.py` does not work.

## 🖥️ Main Menu

```text
Welcome to the Bank Management System!
1. Create Account
2. Login
3. Exit
```

After logging in, users can deposit, withdraw, check their balance, view transactions, change their password, delete the account, or log out.

## 🧠 Python Concepts Practiced

- Classes, objects, and methods
- Functions, loops, and conditionals
- Input validation and exception handling
- Dictionaries, lists, and strings
- Reading and writing JSON files
- Using Python modules

## 🔒 Security Notice

This is a learning project and a banking simulation—not real banking software. Passwords are currently stored as plain text in the local JSON file. Use dummy details only; do not enter real passwords or financial information.

## 🔮 Possible Improvements

- Hash passwords and hide password input
- Use a database such as SQLite
- Add stronger input validation and automated tests
- Build a graphical or web interface

## 👨‍💻 Author

**Keshav Kumar**  
[GitHub profile](https://github.com/keshavkumar-tech1)

Built as a Python project to practice core programming concepts in an interactive application.