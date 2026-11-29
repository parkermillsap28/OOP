
MyCategories = []
file_db = "file_database.txt"
#add predictions for projected amounts
#debt system
#search inside of file_database for duplicate info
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
            print("Category removed")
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
                print("Category updated")
        else:
            print("Category not found")

Calc = Calculator()



while (1):
    print("Please choose one of the following options:")
    print("1. Make a new budget category")
    print("2. Add to a category")
    print("3. Subtract from a category")
    print("4. Display categories")
    print("5. Update weights for budget categories")
    print("6. Remove a category")
    print("7. Display remaining income")
    print("8. Update Income")
    print("0. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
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
    if choice == "2":
        for category in MyCategories:
            Calc.calc_add()
    if choice == "3":
        for category in MyCategories:
            Calc.calc_subtract()
    if choice == "4":
        for category in MyCategories:
            category.display_categories()
    if choice == "5":
            category.update_weights()
    if choice == "6":
        for category in MyCategories:
            category.remove_category()
    if choice == "7":
        Calc.display_income()
    if choice == "8":
        Calc.new_income()
    if choice == "0":
        exit()
