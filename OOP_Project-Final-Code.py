import os
import json
import hashlib
import secrets
import hmac

MyCategories = []
MyDebts = []

file_db = "User_file.txt"


def create_database():

    if not os.path.exists(file_db):

        with open(file_db, "w") as f:
            json.dump({}, f)

        print("User database created!")


def load_database():

    create_database()

    with open(file_db, "r") as f:
        return json.load(f)


def save_database(data):

    with open(file_db, "w") as f:
        json.dump(data, f, indent=4)


def hash_password(password, salt):

    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        100000
    ).hex()


def create_account():

    data = load_database()

    print("\n--- Create Account ---")

    username = input("Create username: ").strip()
    password = input("Create password: ")

    if not username or not password:
        print("Username and password cannot be empty.")
        return None

    if username in data:
        print("Username already exists.")
        return None

    salt = secrets.token_hex(16)

    data[username] = {
        "salt": salt,
        "password": hash_password(password, salt),
        "income": None,
        "budget": None,
        "categories": [],
        "debts": []
    }

    save_database(data)

    print("Account successfully created!")

    return username


def login():

    data = load_database()

    username = input("Enter username: ").strip()
    password = input("Enter password: ")

    if username not in data:
        print("Access denied. User not found.")
        return None

    stored_salt = data[username]["salt"]

    entered_password = hash_password(
        password,
        stored_salt
    )

    if hmac.compare_digest(
        entered_password,
        data[username]["password"]
    ):

        print("Login successful!")
        return username

    else:

        print("Access denied. Incorrect password.")
        return None


def account_system():

    create_database()

    data = load_database()

    if not data:

        print("No existing accounts found.")
        return create_account()

    else:

        print("1. Login")
        print("2. Create new account")

        choice = input("Enter your choice: ")

        if choice == "1":
            return login()

        elif choice == "2":
            return create_account()

        else:
            print("Invalid choice.")
            return None


class Calculator:

    def __init__(self, username):

        self.username = username

        data = load_database()
        user = data[username]

        # Retrieve saved income and budget

        if user["income"] is None:

            self.user_income = int(
                input("What is your current income? ")
            )

            self.budget = self.user_income

        else:

            self.user_income = user["income"]
            self.budget = user["budget"]

            print("Previous financial data loaded!")

        # Retrieve saved categories

        MyCategories.clear()

        for cat in user["categories"]:

            category = Category(
                cat["category"],
                cat["budget"],
                cat["weight"]
            )

            MyCategories.append(category)

        # Retrieve saved debts

        MyDebts.clear()

        for debt in user["debts"]:

            new_debt = Debt(
                debt["debt_name"],
                debt["debt_amount"],
                debt["debt_weight"]
            )

            MyDebts.append(new_debt)

        self.save_data()

    # Save all user information

    def save_data(self):

        data = load_database()

        data[self.username]["income"] = self.user_income
        data[self.username]["budget"] = self.budget

        data[self.username]["categories"] = [
            {
                "category": cat.category,
                "budget": cat.budget,
                "weight": cat.weight
            }
            for cat in MyCategories
        ]

        data[self.username]["debts"] = [
            {
                "debt_name": debt.debt_name,
                "debt_amount": debt.debt_amount,
                "debt_weight": debt.debt_weight
            }
            for debt in MyDebts
        ]

        save_database(data)

    # Add to category

    def calc_add(self):

        while self.user_income > 0:

            print(MyCategories)

            category = input(
                "What category should be edited? "
            )

            if category == "Exit":
                break

            using = None

            for cat in MyCategories:

                if cat.category == category:
                    using = cat
                    break

            if using is not None:

                amount = int(
                    input("Please enter the amount to be added: ")
                )

                if amount < 0:
                    print("Enter a positive amount.")
                    continue

                if self.budget - amount < 0:

                    print("Budget cannot be negative")

                else:

                    self.budget -= amount
                    using.budget += amount

                    self.save_data()

            else:

                print("Please enter a valid category")

    # Subtract from category

    def calc_subtract(self):

        while self.user_income > 0:

            print(MyCategories)

            category = input(
                "What category should be edited? "
            )

            if category == "Exit":
                break

            using = None

            for cat in MyCategories:

                if cat.category == category:
                    using = cat
                    break

            if using is not None:

                amount = int(
                    input("Please enter the amount to be subtracted: ")
                )

                if amount < 0:
                    print("Enter a positive amount.")
                    continue

                if using.budget - amount < 0:

                    print("Budget cannot be negative")

                else:

                    self.budget += amount
                    using.budget -= amount

                    self.save_data()

            else:

                print("Please enter a valid category")

    # Display income

    def display_income(self):

        print("Starting Income Amount:", self.user_income)
        print("Budget remaining:", self.budget)

    # Update income

    def new_income(self):

        new_income = int(
            input("Please enter a new income amount: ")
        )

        self.user_income = new_income
        self.budget = new_income

        self.save_data()

        print("Income updated!")


class Debt:

    def __init__(self, debt_name="", debt_amount=0, debt_weight=0):

        self.debt_name = debt_name
        self.debt_amount = debt_amount
        self.debt_weight = debt_weight

    # Add new debt

    def add_new_debt(self):

        self.debt_name = input("Please enter a new debt name: ")

        self.debt_amount = int(
            input("Please enter the amount of debt: ")
        )

        self.debt_weight = int(
            input("Please enter the weight in percent: ")
        )

        MyDebts.append(self)

        Calc.save_data()

    # Delete debt

    def delete_debt(self):

        rem_debt = input("Please enter a debt to delete: ")

        found = None

        for debt in MyDebts:

            if debt.debt_name == rem_debt:
                found = debt
                break

        if found:

            MyDebts.remove(found)

            Calc.save_data()

            print("Debt removed")

        else:

            print("Debt not found")

    # Display debts

    def display_debt(self):

        for debt in MyDebts:

            print(
                debt.debt_name,
                debt.debt_amount,
                debt.debt_weight
            )

    # Update debt

    def update_debts(self):

        debtname = input("Please enter a debt name: ")

        found = None

        for debt in MyDebts:

            if debtname == debt.debt_name:
                found = debt
                break

        if found:

            new_weight = int(
                input("Enter new weight in percent: ")
            )

            total = (
                sum(debt.debt_weight for debt in MyDebts)
                - found.debt_weight
                + new_weight
            )

            if total > 100:

                print("Cannot add weight---exceeds total income")

            else:

                found.debt_weight = new_weight

                percent = found.debt_weight / 100

                found.debt_amount = Calc.user_income * percent

                Calc.save_data()

                print("Debt updated")

        else:

            print("Debt not found")


class Category:

    def __init__(self, category="", budget=0, weight=0):

        self.category = category
        self.budget = budget
        self.weight = weight

    # Create category

    def new_category(self):

        self.category = input(
            "Please enter a new category: "
        )

        self.budget = int(
            input("Please enter the starting budget: ")
        )

        self.weight = int(
            input("Please enter the weight in percent: ")
        )

    # Remove category

    def remove_category(self):

        rem_category = input(
            "Please enter a category to remove: "
        )

        found = None

        for cat in MyCategories:

            if cat.category == rem_category:
                found = cat
                break

        if found:

            Calc.budget += found.budget

            MyCategories.remove(found)

            Calc.save_data()

            print("Category removed")

        else:

            print("Category not found")

    # Display category

    def display_categories(self):

        print(self.category)
        print(self.budget)

    # Update category weights

    def update_weights(self):

        wghtdcat = input(
            "Enter a category to be updated: "
        )

        found = None

        for cat in MyCategories:

            if wghtdcat == cat.category:
                found = cat
                break

        if found:

            new_weight = int(
                input("Enter new weight in percent: ")
            )

            total = (
                sum(cat.weight for cat in MyCategories)
                - found.weight
                + new_weight
            )

            if total > 100:

                print("Cannot add weight---exceeds total income")

            else:

                found.weight = new_weight

                percent = found.weight / 100

                found.budget = Calc.user_income * percent

                Calc.save_data()

        else:

            print("Category not found")



username = account_system()

if username is not None:

    Calc = Calculator(username)


    while True:

        print("\nPlease choose one of the following options:")
        print("1. Category Menu")
        print("2. Income Menu")
        print("3. Debt Menu")
        print("0. Exit")

        choice = input("Enter your choice: ")

        # CATEGORY MENU

        if choice == "1":

            print("1. Make a new budget category")
            print("2. Add to a category")
            print("3. Subtract from a category")
            print("4. Display categories")
            print("5. Update weights for budget categories")
            print("6. Remove a category")
            print("0. Return to main menu")

            catchoice = input("Enter your choice: ")

            if catchoice == "1":

                category = Category()

                category.new_category()

                total_weight = (
                    sum(cat.weight for cat in MyCategories)
                    + category.weight
                )

                if total_weight > 100:

                    print("Cannot add category---exceeds total income")

                else:

                    MyCategories.append(category)

                    percent = category.weight / 100

                    category.budget += Calc.user_income * percent

                    Calc.budget -= Calc.user_income * percent

                    Calc.save_data()

            elif catchoice == "2":

                Calc.calc_add()

            elif catchoice == "3":

                Calc.calc_subtract()

            elif catchoice == "4":

                for category in MyCategories:
                    category.display_categories()

            elif catchoice == "5":

                Category().update_weights()

            elif catchoice == "6":

                if MyCategories:
                    Category().remove_category()

            elif catchoice == "0":
                continue

        # INCOME MENU

        elif choice == "2":

            print("1. Display remaining income")
            print("2. Update Income")
            print("0. Return to main menu")

            incochoice = input("Enter your choice: ")

            if incochoice == "1":

                Calc.display_income()

            elif incochoice == "2":

                Calc.new_income()

            elif incochoice == "0":
                continue

        # DEBT MENU

        elif choice == "3":

            print("1. Add a debt")
            print("2. Delete a debt")
            print("3. Display debts")
            print("4. Update debts")
            print("0. Return to main menu")

            debtchoice = input("Enter your choice: ")

            if debtchoice == "1":

                Debt().add_new_debt()

            elif debtchoice == "2":

                Debt().delete_debt()

            elif debtchoice == "3":

                Debt().display_debt()

            elif debtchoice == "4":

                Debt().update_debts()

            elif debtchoice == "0":
                continue

        elif choice == "0":

            Calc.save_data()

            print("Data saved. Goodbye!")

            break

        else:

            print("Invalid choice.")

else:

    print("Program terminated.")
