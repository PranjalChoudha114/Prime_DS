
# ============================================================
#                    NEXUS BANK SYSTEM
# ============================================================
# Concepts:
#   1. Object-Oriented Programming
#   2. Encapsulation and Abstraction
#   3. Object Composition
#   4. File Handling and JSON
#   5. Exception Handling
#   6. Static Methods and Class Methods
#   7. Properties and Type Hinting
#   8. Authentication and Hashing
#   9. Input Validation
# ============================================================


# ---------------------- IMPORTS -----------------------------

import json
import hashlib
import secrets
import hmac
import re

from datetime import datetime
from pathlib import Path
from getpass import getpass
from uuid import uuid4


# --------------------- CONFIGURATION ------------------------

BANK_NAME = "NEXUS BANK"
MAX_PROFILES = 4
MAX_LOGIN_ATTEMPTS = 3

# Store the data file beside the Python source file.
DATA_FILE = Path(__file__).resolve().parent / "bank_data.json"


# ============================================================
# CLASS 1: SECURITY
# ============================================================
# Responsible for hashing and verifying bank PINs.
# We never need to store the original PIN in the JSON file.
# ============================================================

class Security:

    @staticmethod
    def hash_pin(pin, salt=None):

        # Generate a random salt for every new PIN.
        if salt is None:
            salt = secrets.token_hex(16)

        # Convert the PIN and salt into bytes before hashing.
        hashed_pin = hashlib.pbkdf2_hmac(
            "sha256",
            pin.encode(),
            bytes.fromhex(salt),
            600_000
        ).hex()

        return salt, hashed_pin

    @staticmethod
    def verify_pin(pin, salt, stored_hash):

        # Hash the entered PIN using the original salt.
        _, calculated_hash = Security.hash_pin(pin, salt)

        # Compare hashes using a timing-resistant comparison.
        return hmac.compare_digest(
            calculated_hash,
            stored_hash
        )


# ============================================================
# CLASS 2: VALIDATOR
# ============================================================
# Responsible for collecting and validating user input.
# This prevents invalid input from crashing the application.
# ============================================================

class Validator:

    @staticmethod
    def text(prompt):

        while True:
            value = input(prompt).strip()

            if value:
                return value

            print("This field cannot be empty.")

    @staticmethod
    def age():

        while True:
            try:
                age = int(input("Enter age: "))

                if 18 <= age <= 120:
                    return age

                print("Age must be between 18 and 120.")

            except ValueError:
                print("Please enter a valid integer.")

    @staticmethod
    def email():

        while True:
            email = input("Enter email: ").strip()

            # Basic email format validation.
            pattern = r"[^@\s]+@[^@\s]+\.[^@\s]+"

            if re.fullmatch(pattern, email):
                return email

            print("Invalid email format.")

    @staticmethod
    def phone():

        while True:
            phone = input("Enter 10-digit phone number: ").strip()

            if re.fullmatch(r"[0-9]{10}", phone):
                return phone

            print("Phone number must contain 10 digits.")

    @staticmethod
    def pin():

        while True:

            # getpass hides the entered PIN in supported terminals.
            pin = getpass("Create a 6-digit bank PIN: ")

            if not re.fullmatch(r"[0-9]{6}", pin):
                print("PIN must contain exactly 6 digits.")
                continue

            confirm = getpass("Confirm your PIN: ")

            if pin != confirm:
                print("PINs do not match.")
                continue

            return pin

    @staticmethod
    def amount():

        while True:
            try:
                amount = int(input("Enter amount (Rs.): "))

                if amount > 0:
                    return amount

                print("Amount must be greater than zero.")

            except ValueError:
                print("Enter a valid whole-number amount.")


# ============================================================
# CLASS 3: USER
# ============================================================
# Represents the personal information of an account holder.
# ============================================================

class User:

    def __init__(self, name, age, email, phone, address):

        # Instance attributes: unique to each User object.
        self.name = name
        self.age = age
        self.email = email
        self.phone = phone
        self.address = address

    def view_details(self):

        print("\n" + "-" * 45)
        print("PERSONAL INFORMATION")
        print("-" * 45)

        print(f"Full Name : {self.name}")
        print(f"Age       : {self.age}")
        print(f"Email     : {self.email}")
        print(f"Phone     : {self.phone}")
        print(f"Address   : {self.address}")

    def update_details(self):

        while True:

            print("\n====== UPDATE PROFILE ======")
            print("1. Update Name")
            print("2. Update Age")
            print("3. Update Email")
            print("4. Update Phone")
            print("5. Update Address")
            print("6. Back")

            choice = input("Select an option: ")

            if choice == "1":
                self.name = Validator.text("Enter new name: ")

            elif choice == "2":
                self.age = Validator.age()

            elif choice == "3":
                self.email = Validator.email()

            elif choice == "4":
                self.phone = Validator.phone()

            elif choice == "5":
                self.address = Validator.text("Enter new address: ")

            elif choice == "6":
                return

            else:
                print("Invalid option.")
                continue

            print("Profile updated successfully.")

    def to_dict(self):

        # Convert the User object into a dictionary.
        # JSON cannot directly serialize custom Python objects.

        return {
            "name": self.name,
            "age": self.age,
            "email": self.email,
            "phone": self.phone,
            "address": self.address
        }

    @classmethod
    def from_dict(cls, data):

        # Reconstruct a User object from stored dictionary data.
        return cls(**data)


# ============================================================
# CLASS 4: TRANSACTION
# ============================================================
# Represents one banking transaction.
# Every deposit and withdrawal creates a Transaction object.
# ============================================================

class Transaction:

    def __init__(
        self,
        transaction_type,
        amount,
        balance_after,
        transaction_id=None,
        timestamp=None
    ):

        self.transaction_type = transaction_type
        self.amount = amount
        self.balance_after = balance_after

        # Generate a unique transaction identifier.
        self.transaction_id = transaction_id or uuid4().hex

        # Record the current date and time.
        self.timestamp = timestamp or datetime.now().isoformat(
            sep=" ",
            timespec="seconds"
        )

    def display(self):

        print("-" * 45)
        print(f"Transaction ID : {self.transaction_id}")
        print(f"Type           : {self.transaction_type}")
        print(f"Amount         : Rs. {self.amount:,}")
        print(f"Balance After  : Rs. {self.balance_after:,}")
        print(f"Date and Time  : {self.timestamp}")

    def to_dict(self):

        return {
            "transaction_id": self.transaction_id,
            "transaction_type": self.transaction_type,
            "amount": self.amount,
            "balance_after": self.balance_after,
            "timestamp": self.timestamp
        }

    @classmethod
    def from_dict(cls, data):

        return cls(**data)


# ============================================================
# CLASS 5: BANK ACCOUNT
# ============================================================
# The core banking class.
#
# Each BankAccount contains:
#   - A User object
#   - Account ID
#   - Hashed PIN and salt
#   - Account balance
#   - List of Transaction objects
# ============================================================

class BankAccount:

    def __init__(
        self,
        account_id,
        user,
        salt,
        pin_hash,
        balance=0,
        transactions=None,
        created_at=None
    ):

        self.account_id = account_id
        self.user = user

        # Double underscores activate name mangling.
        # These attributes should be accessed through methods.
        self.__salt = salt
        self.__pin_hash = pin_hash
        self.__balance = balance

        # Avoid using a mutable list as a default parameter.
        self.transactions = (
            transactions if transactions is not None else []
        )

        self.created_at = created_at or datetime.now().isoformat(
            sep=" ",
            timespec="seconds"
        )

    @property
    def balance(self):

        # Provides read-only access through account.balance.
        return self.__balance

    def authenticate(self, pin):

        return Security.verify_pin(
            pin,
            self.__salt,
            self.__pin_hash
        )

    def deposit(self, amount):

        if type(amount) is not int or amount <= 0:
            raise ValueError("Deposit must be a positive integer.")

        # Modify the balance of this particular object.
        self.__balance += amount

        # Create and store a transaction record.
        transaction = Transaction(
            "DEPOSIT",
            amount,
            self.__balance
        )

        self.transactions.append(transaction)

        print(f"\nSuccessfully deposited Rs. {amount:,}")
        self.check_balance()

    def withdraw(self, amount):

        if type(amount) is not int or amount <= 0:
            raise ValueError("Withdrawal must be a positive integer.")

        if amount > self.__balance:
            raise ValueError("Insufficient account balance.")

        self.__balance -= amount

        transaction = Transaction(
            "WITHDRAWAL",
            amount,
            self.__balance
        )

        self.transactions.append(transaction)

        print(f"\nSuccessfully withdrawn Rs. {amount:,}")
        self.check_balance()

    def check_balance(self):

        print(f"\nAvailable Balance: Rs. {self.__balance:,}")

    def view_details(self):

        print("\n" + "=" * 45)
        print("BANK ACCOUNT DETAILS")
        print("=" * 45)

        print(f"Account ID : {self.account_id}")
        print(f"Created On : {self.created_at}")
        print("Status     : ACTIVE")

        # Calling a method belonging to another object.
        self.user.view_details()

        self.check_balance()

    def view_history(self):

        print("\n====== TRANSACTION HISTORY ======")

        if not self.transactions:
            print("No transactions found.")
            return

        # Display newest transactions first.
        for transaction in reversed(self.transactions):
            transaction.display()

        print(f"\nTotal Transactions: {len(self.transactions)}")

    def change_pin(self):

        old_pin = getpass("Enter current PIN: ")

        if not self.authenticate(old_pin):
            print("Incorrect PIN.")
            return

        new_pin = Validator.pin()

        # Generate a fresh salt and hash for the new PIN.
        self.__salt, self.__pin_hash = Security.hash_pin(new_pin)

        print("Bank PIN changed successfully.")

    def to_dict(self):

        # Convert the complete account into JSON-compatible data.

        return {
            "account_id": self.account_id,
            "user": self.user.to_dict(),
            "salt": self.__salt,
            "pin_hash": self.__pin_hash,
            "balance": self.__balance,
            "created_at": self.created_at,
            "transactions": [
                transaction.to_dict()
                for transaction in self.transactions
            ]
        }

    @classmethod
    def from_dict(cls, data):

        # Reconstruct nested objects from stored dictionaries.
        user = User.from_dict(data["user"])

        transactions = [
            Transaction.from_dict(transaction)
            for transaction in data["transactions"]
        ]

        return cls(
            account_id=data["account_id"],
            user=user,
            salt=data["salt"],
            pin_hash=data["pin_hash"],
            balance=data["balance"],
            transactions=transactions,
            created_at=data["created_at"]
        )


# ============================================================
# CLASS 6: BANK SYSTEM
# ============================================================
# Controls the complete application.
#
# Responsibilities:
#   - Registration
#   - Login and authentication
#   - Dashboard navigation
#   - Saving and loading accounts
# ============================================================

class BankSystem:

    def __init__(self):

        # Dictionary storing BankAccount objects.
        # Key   -> Account ID
        # Value -> BankAccount object

        self.accounts = {}

        # Restore existing accounts when the program starts.
        self.load_data()

    @staticmethod
    def header(title):

        print("\n" + "=" * 50)
        print(title.center(50))
        print("=" * 50)

    @staticmethod
    def pause():

        input("\nPress Enter to continue...")

    def generate_account_id(self):

        while True:

            # Generate an imaginary unique bank account ID.
            account_id = f"NXB{secrets.randbelow(900000) + 100000}"

            # Ensure that the ID does not already exist.
            if account_id not in self.accounts:
                return account_id

    # --------------------------------------------------------
    # FILE HANDLING: SAVE DATA
    # --------------------------------------------------------

    def save_data(self):

        # Dictionary comprehension converts all accounts.
        data = {
            account_id: account.to_dict()
            for account_id, account in self.accounts.items()
        }

        # Write to a temporary file before replacing the original.
        # This reduces the risk of leaving a partially written file.
        temp_file = DATA_FILE.with_suffix(".tmp")

        with open(temp_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        temp_file.replace(DATA_FILE)

    # --------------------------------------------------------
    # FILE HANDLING: LOAD DATA
    # --------------------------------------------------------

    def load_data(self):

        # First execution: no data file exists yet.
        if not DATA_FILE.exists():
            return

        try:

            with open(DATA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            # Reconstruct all BankAccount objects.
            self.accounts = {
                account_id: BankAccount.from_dict(account_data)
                for account_id, account_data in data.items()
            }

        except (OSError, ValueError, KeyError, TypeError, AttributeError):

            # Do not silently overwrite unreadable account data.
            raise RuntimeError(
                "Unable to load bank data. "
                "Check bank_data.json before restarting."
            )

    # --------------------------------------------------------
    # REGISTRATION
    # --------------------------------------------------------

    def register(self):

        self.header("CREATE BANK ACCOUNT")

        # Enforce the maximum number of profiles.
        if len(self.accounts) >= MAX_PROFILES:

            print("Maximum account limit reached.")
            print(f"Only {MAX_PROFILES} profiles are allowed.")

            self.pause()
            return

        print("Use fictional information for this project.\n")

        # Collect personal information.
        name = Validator.text("Enter full name: ")
        age = Validator.age()
        email = Validator.email()
        phone = Validator.phone()
        address = Validator.text("Enter address: ")

        # Create and confirm a fictional bank PIN.
        pin = Validator.pin()

        # Convert the PIN into a salted hash.
        salt, pin_hash = Security.hash_pin(pin)

        # Generate the account ID automatically.
        account_id = self.generate_account_id()

        # Create the User object.
        user = User(name, age, email, phone, address)

        # Pass the User object into BankAccount.
        account = BankAccount(
            account_id,
            user,
            salt,
            pin_hash
        )

        # Store the account object in the dictionary.
        self.accounts[account_id] = account

        # Save the account permanently.
        self.save_data()

        self.header("ACCOUNT CREATED SUCCESSFULLY")

        print(f"Account Holder : {name}")
        print(f"Account ID     : {account_id}")
        print("Initial Balance: Rs. 0")
        print("\nSave your Account ID for future login.")

        self.pause()

    # --------------------------------------------------------
    # LOGIN AND AUTHENTICATION
    # --------------------------------------------------------

    def login(self):

        self.header("SECURE LOGIN")

        account_id = input(
            "Enter Account ID (or 0 to go back): "
        ).strip().upper()

        if account_id == "0":
            return

        # Retrieve the account object using its ID.
        account = self.accounts.get(account_id)

        if account is None:
            print("Account does not exist.")
            self.pause()
            return

        # Allow only three attempts during this login session.
        for attempt in range(MAX_LOGIN_ATTEMPTS):

            pin = getpass("Enter your bank PIN: ")

            if account.authenticate(pin):

                print("\nAuthentication successful.")
                print(f"Welcome, {account.user.name}!")

                # Open the authenticated account dashboard.
                self.dashboard(account)
                return

            remaining = MAX_LOGIN_ATTEMPTS - attempt - 1

            print(f"Incorrect PIN. Attempts left: {remaining}")

        print("\nLogin failed. Returning to main menu.")
        self.pause()

    # --------------------------------------------------------
    # ACCOUNT DASHBOARD
    # --------------------------------------------------------

    def dashboard(self, account):

        while True:

            self.header("ACCOUNT DASHBOARD")

            print(f"Welcome    : {account.user.name}")
            print(f"Account ID : {account.account_id}")
            print("-" * 50)

            print("1. View Account Details")
            print("2. Update Personal Details")
            print("3. Check Account Balance")
            print("4. Deposit Money")
            print("5. Withdraw Money")
            print("6. Transaction History")
            print("7. Change Bank PIN")
            print("8. Logout / Back")

            choice = input("\nSelect an option: ")

            try:

                if choice == "1":
                    account.view_details()

                elif choice == "2":
                    account.user.update_details()
                    self.save_data()

                elif choice == "3":
                    account.check_balance()

                elif choice == "4":
                    amount = Validator.amount()
                    account.deposit(amount)
                    self.save_data()

                elif choice == "5":
                    amount = Validator.amount()
                    account.withdraw(amount)
                    self.save_data()

                elif choice == "6":
                    account.view_history()

                elif choice == "7":
                    account.change_pin()
                    self.save_data()

                elif choice == "8":
                    print("Logged out successfully.")
                    return

                else:
                    print("Invalid option.")

            except ValueError as error:

                # Handle invalid banking operations gracefully.
                print(f"\nTransaction failed: {error}")

            self.pause()

    # --------------------------------------------------------
    # MAIN APPLICATION
    # --------------------------------------------------------

    def run(self):

        while True:

            self.header(BANK_NAME)

            print("Personal Banking Management System")
            print("-" * 50)

            print(
                f"Registered Profiles: "
                f"{len(self.accounts)}/{MAX_PROFILES}"
            )

            print("\n1. Create New Profile")
            print("2. Login to Bank Account")
            print("3. Exit Application")

            choice = input("\nSelect an option: ")

            if choice == "1":
                self.register()

            elif choice == "2":
                self.login()

            elif choice == "3":
                self.save_data()
                print("\nThank you for using Nexus Bank.")
                break

            else:
                print("Invalid option. Please try again.")


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":

    try:

        # Create the main BankSystem object.
        bank = BankSystem()

        # Start the application.
        bank.run()

    except KeyboardInterrupt:

        # Handle Ctrl+C without displaying a long traceback.
        print("\n\nApplication terminated by user.")

    except (RuntimeError, OSError) as error:

        # Handle serious storage-related errors.
        print(f"\nApplication error: {error}")
