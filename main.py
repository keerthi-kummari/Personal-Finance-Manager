from expense import Expense
from file_manager import save_expense, load_expenses
from reports import total_expense, category_summary
from utils import validate_amount

def add_expense():
    amount = validate_amount(input("Enter amount: "))
    if amount is None:
        return

    category = input("Enter category: ")
    date = input("Enter date (YYYY-MM-DD): ")
    desc = input("Enter description: ")

    exp = Expense(amount, category, date, desc)
    save_expense(exp)

    print("✅ Expense Added!")

def view_expenses():
    expenses = load_expenses()
    for e in expenses:
        print(e)

def show_summary():
    expenses = load_expenses()
    print("Total Expense:", total_expense(expenses))

    summary = category_summary(expenses)
    for cat, amt in summary.items():
        print(f"{cat}: ₹{amt}")

def menu():
    while True:
        print("\n===== FINANCE MANAGER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Summary")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            show_summary()
        elif choice == '4':
            break
        else:
            print("Invalid choice!")

menu()