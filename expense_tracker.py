import json
from datetime import datetime

# -------------------------------
# File Handling (Load & Save)
# -------------------------------

DATA_FILE = "expenses.json"

def load_expenses():
    """Load expenses from file or return an empty list."""
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.decoder.JSONDecodeError:
        return []


def save_expenses(expenses):
    """Save the expenses list to the JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)

# -------------------------------
# Add a New Expense
# -------------------------------

def add_expense(expenses):
    """Add a new expense entry."""
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount! Try again.")
        return

    category = input("Enter category (Food, Transport, Entertainment, etc.): ")
    
    date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    if date_input.strip() == "":
        date = datetime.now().strftime("%Y-%m-%d")
    else:
        date = date_input

    expense = {
        "amount": amount,
        "category": category,
        "date": date
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("\nExpense added successfully!\n")

# -------------------------------
# Summary Functions
# -------------------------------

def total_spending(expenses):
    """Returns total spending."""
    return sum(exp["amount"] for exp in expenses)


def spending_by_category(expenses, category):
    """Returns total spending for a specific category."""
    return sum(exp["amount"] for exp in expenses if exp["category"].lower() == category.lower())


def spending_over_time(expenses):
    """Show daily, monthly summary."""
    summary = {}

    for exp in expenses:
        date = exp["date"]
        amount = exp["amount"]
        summary[date] = summary.get(date, 0) + amount

    print("\n--- Spending Over Time (Daily) ---")
    for date, total in summary.items():
        print(f"{date}: ₹{total}")
    print()

# -------------------------------
# View Summary Menu
# -------------------------------

def view_summary(expenses):
    while True:
        print("\n--- Summary Menu ---")
        print("1. View total spending")
        print("2. View spending by category")
        print("3. View spending over time")
        print("4. Back to main menu")

        choice = input("Choose an option: ")

        if choice == "1":
            print(f"\nTotal Spending: ₹{total_spending(expenses)}\n")
        
        elif choice == "2":
            category = input("Enter category name: ")
            print(f"\nTotal spending on {category}: ₹{spending_by_category(expenses, category)}\n")

        elif choice == "3":
            spending_over_time(expenses)

        elif choice == "4":
            break
        else:
            print("Invalid choice. Try again.")

# -------------------------------
# Main Menu
# -------------------------------

def main():
    expenses = load_expenses()

    while True:
        print("\n===== Personal Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_summary(expenses)

        elif choice == "3":
            print("Exiting... Your data is saved.")
            break

        else:
            print("Invalid choice! Try again.")

# Run program
main()
