import datetime

def add_expense():
    amount = input("Enter amount: ")
    category = input("Enter category (Food/Travel/Shopping/Other): ")
    date = datetime.date.today()

    with open("expenses.txt", "a") as file:
        file.write(f"{date}, {amount}, {category}\n")

    print("Expense added successfully!\n")


def view_expenses():
    print("\n--- Your Expenses ---")
    try:
        with open("expenses.txt", "r") as file:
            data = file.readlines()

            if not data:
                print("No expenses found.\n")
                return

            for line in data:
                print(line.strip())
    except FileNotFoundError:
        print("You don't have any expenses yet.\n")


def total_expense():
    total = 0
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                parts = line.split(", ")
                amount = float(parts[1])
                total += amount
        print(f"\nTotal Expenses: ₹{total}\n")
    except FileNotFoundError:
        print("No expenses to calculate.\n")


while True:
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        break
    else:
        print("Invalid choice, try again.\n")

