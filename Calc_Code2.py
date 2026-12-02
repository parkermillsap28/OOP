
MyCategories = []
MyDebts = []
file_db = "file_database.txt"
#add predictions for projected amounts

class Calculator:
    def __init__(self):
        self.user_income = int(input("What is your current income? "))
        self.budget = self.user_income
        try:
            with open(file_db, "a+") as f:
                user_info = f"User Income ={self.user_income}, Budget ={self.budget}\n"
                f.seek(0)
                if user_info in f.readlines():
                        print("Data already exists")
                        f.close()
                        self.display_income()
                        new_input = input("Would you like to overwrite it? (y/n): ")
                        if new_input == "y":
                            with open(file_db, "w") as f:
                                f.writelines("")
                                f.close()
                            with open(file_db, "a") as f:
                                f.write(f"{user_info}\n")
                                f.close()
                        if new_input == "n":
                            return

                else:
                    with open(file_db, "a") as f:
                        f.write(f"{user_info}\n")
                        f.close()
        except FileNotFoundError:
            return
    def calc_add(self):
        while self.user_income > 0:
            print(MyCategories)
            category = input("What category should be edited?")
            if category == "Exit":
                break
            for cat in MyCategories:
                if cat.category == category:
                    using = cat
                    break
            if using in MyCategories:
                amount = int(input("Please enter the amount to be added: "))
                if self.budget - amount < 0:
                    print("Budget cannot be negative")
                    break
                else:
                    self.budget = self.budget - amount
                    using.budget = using.budget + amount

            else:
                print("Please enter a valid category")
    def calc_subtract(self):
        while self.user_income > 0:
            print(MyCategories)
            category = input("What category should be edited?")
            if category == "Exit":
                break
            for cat in MyCategories:
                if cat.category == category:
                    using = cat
                    break
            if using in MyCategories:
                amount = int(input("Please enter the amount to be subtracted: "))
                if using.budget - amount < 0:
                    print("Budget cannot be negative")
                    break
                else:
                    self.budget = self.budget + amount
                    using.budget = using.budget - amount
    def display_income(self):
        print("Starting Income Amount: ", self.user_income)
        print("Budget remaining: ", self.budget)
    def new_income(self):
        new_income = int(input("Please enter a new income amount: "))
        old_info = f"User Income ={self.user_income}, Budget ={self.budget}\n"
        new_info = f"User Income = {new_income}, Budget = {new_income}\n"
        with open(file_db, "r") as f:
            lines = f.readlines()
        updating_income = []
        for line in lines:
                if old_info == line:
                    updating_income.append(new_info)
                else:
                    updating_income.append(line)
        with open(file_db, "w") as f:
            f.writelines(updating_income)
        self.user_income = new_income
        self.budget = new_income


class Debt:
    def __init__(self):
        self.debt_name = ""
        self.debt_amount = 0
        self.debt_weight = 0
    def add_new_debt(self):
        self.debt_name = input("Please enter a new debt: ")
        self.debt_amount = int(input("Please enter the amount of debt: "))
        self.debt_weight = int(input("Please enter the weight in percent: "))
        try:
            with open(file_db, "a") as f:
                user_info = f"Debt Name = {self.debt_name}, Debt Amount = {self.debt_amount}, Debt Weight = {self.debt_weight}\n"
                f.write(f"{user_info}\n")
                f.close()
        except FileNotFoundError:
            return
    def delete_debt(self):
        rem_debt = input("Please enter a debt to delete: ")
        found = None
        for debt in MyDebts:
            if debt.debt_name == rem_debt:
                found = debt
                break
        if found:
            MyDebts.remove(found)
            with open(file_db, "r") as f:
                lines = f.readlines()
            updating_lines = []
            removed_debt = f"Debt Name = {found.debt_name},"
            for line in lines:
                if not line.startswith(removed_debt):
                    updating_lines.append(line)
            with open(file_db, "w") as f:
                f.writelines(updating_lines)
            print("Debt removed")
        else:
            print("Debt not found")
    def display_debt(self):
        print(MyDebts)
    def update_debts(self):
        debtname = input("Please enter a new debt name: ")
        found = None
        for debt in MyDebts:
            if debtname == debt.debt_name:
                found = debt
                break
        if found:
            new_weight = int(input("Enter new weight in percent: "))
            total = sum(debt.weight for debt in MyDebts) - found.weight + new_weight
            if total > 100:
                print("Cannot add weight---exceeds total income")
            else:
                found.weight = new_weight
                percent = found.weight / 100
                found.debt_amount = Calc.user_income * percent
                updating_weight = f"Debt_name = {found.debt_name},"
                new_line = f"Debt_name = {found.debt_name}, Debt Amount = {found.debt_amount}, Debt Weight = {found.debt_weight}\n"
                try:
                    with open(file_db, "r") as f:
                        lines = f.readlines()
                    updating_lines = []
                    for line in lines:
                        if line.startswith(updating_weight):
                            updating_lines.append(new_line)
                        else:
                            updating_lines.append(line)
                    with open(file_db, "w") as f:
                        f.writelines(updating_lines)
                    print("Debt updated")
                except FileNotFoundError:
                    print("Debt not found")

        else:
            print("Debt not found")


class Category:
    def __init__(self):
        self.category = ""
        self.budget = 0
        self.weight = 0
    def new_category(self):
        new_category = input("Please enter a new category: ")
        self.category = new_category
        self.budget = int(input("Please enter the starting budget: "))
        self.weight = int(input("Please enter the weight in percent: "))
       
    def remove_category(self):
        rem_category = input("Please enter a category to remove: ")
        found = None
        for cat in MyCategories:
            if cat.category == rem_category:
                found = cat
                break
        if found:
            Calc.budget = Calc.budget + found.budget
            MyCategories.remove(found)
        else:
            print("Category not found")
    def display_categories(self):
        print(self.category)
        print(self.budget)
    def update_weights(self):
        wghtdcat = input("Enter a category to be updated: ")
        found = None
        for cat in MyCategories:
            if wghtdcat == cat.category:
                found = cat
                break
        if found:
            new_weight = int(input("Enter new weight in percent: "))

            total = sum(cat.weight for cat in MyCategories) - found.weight + new_weight
            if total > 100:
                print("Cannot add weight---exceeds total income")
            else:
                found.weight = new_weight
                percent = found.weight / 100
                found.budget = Calc.user_income * percent
        else:
            print("Category not found")


Calc = Calculator()



while (1):
    print("Please choose one of the following options:")
    print("1. Category Menu")
    print("2. Income Menu")
    print("3. Debt Menu")
    print("0. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        print("1. Make a new budget category")
        print("2. Add to a category")
        print("3. Subtract from a category")
        print("4. Display categories")
        print("5. Update weights for budget categories")
        print("6. Remove a category")
        print("0. Return to main menu")
        catchoice =  input("Enter your choice: ")
        if catchoice == "1":
            category = Category()
            category.new_category()
            total_weight = sum(cat.weight for cat in MyCategories) + category.weight
            if total_weight > 100:
                print("Cannot add category---exceeds total income")
            else:
                MyCategories.append(category)
                percent = category.weight / 100
                category.budget = category.budget + Calc.user_income * percent
                Calc.budget = Calc.budget - Calc.user_income * percent
        if catchoice == "2":
            for category in MyCategories:
                Calc.calc_add()
        if catchoice == "3":
            for category in MyCategories:
                Calc.calc_subtract()
        if catchoice == "4":
            for category in MyCategories:
                category.display_categories()
        if catchoice == "5":
                category.update_weights()
        if catchoice == "6":
            if MyCategories:
                Category.remove_category(Category())
        if catchoice == "0":
            continue
    if choice == "2":
        print("1. Display remaining income")
        print("2. Update Income")
        print("0. Return to main menu")
        incochoice = input("Enter your choice: ")
        if incochoice == "1":
            Calc.display_income()
        if incochoice == "2":
            Calc.new_income()
        if incochoice == "0":
            continue

    if choice == "3":
        print("1. Add a debt")
        print("2. Delete a debt")
        print("3. Display debts")
        print("4. Update debts")
        print("0. Return to main menu")
        debtchoice = input("Enter your choice: ")
        if debtchoice == "1":
            for debt in MyDebts:
                debt.add_new_debt()
        if debtchoice == "2":
            for debt in MyDebts:
                debt.delete_debt()
        if debtchoice == "3":
            for debt in MyDebts:
                debt.display_debt()
        if debtchoice == "4":
            for debt in MyDebts:
                debt.update_debts()
        elif debtchoice == "0":
            continue


