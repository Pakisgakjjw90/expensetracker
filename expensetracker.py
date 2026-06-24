import json

class Expense:
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount
    def __str__(self):
        return f"{self.name} price:{self.amount}"

class ExpenseTracker:
    def __init__(self):
        self.expenses = []
    def add_expense(self, expense):
        self.expenses.append(expense)
    def view_expenses(self):
        for ex in self.expenses:
            print(ex)
    def total_spent(self):
        total = 0
        for ex in self.expenses:
            total += ex.amount
        return total

print("Welcome to expense tracker")
bill = ExpenseTracker()

try:
    with open("expensetracker.json", "r") as file:
        data = json.load(file)
        for item in data:
            bill.add_expense(Expense(item["name"], item["amount"]))
except FileNotFoundError:
    print("No saved expenses found, starting fresh")

while True:
    option = int(input("1)Add expense 2)View expenses 3)Total expenses 4)Exit tracker: "))
    if option == 1:
        name = input("Enter products name: ")
        amount = int(input("Enter amount/price of the object: "))
        e1 = Expense(name, amount)
        bill.add_expense(e1)
    elif option == 2:
        if len(bill.expenses) == 0:
            print("No objects added")
        else:
            print("The objects and their expenses are:")
            bill.view_expenses()
    elif option == 3:
        if len(bill.expenses) == 0:
            print("No objects added")
        else:
            print("Total expenses:", bill.total_spent())
    elif option == 4:
        data = [{"name": ex.name, "amount": ex.amount} for ex in bill.expenses]
        with open("expensetracker.json", "w") as file:
            json.dump(data, file)
        print("Exiting expense tracker")
        break
    else:
        print("Invalid choice please try again")