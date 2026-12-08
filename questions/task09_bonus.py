"""
=========================================
Bonus Task - Expense Tracker Application
=========================================

Congratulations!

Now it's time to combine everything you've learned.

Create a complete Expense Tracker application using the
functions you implemented in the previous tasks.

Your application should display the following menu:

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose:

-----------------------------------------

Requirements

1. Store all expenses in a list.
2. Implement the following functions:

- add_expense(expenses)
- show_expenses(expenses)
- calculate_total(expenses)
- search_expense(expenses)
- save_expenses(expenses)

3. Use a loop so the menu keeps appearing until the user
   chooses Exit.

4. Call the appropriate function based on the user's menu choice.

5. Validate the expense category using the following options:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

6. Save all expenses to:

data/expenses.txt

-----------------------------------------

Example

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose: 1

Category: Food and Beverage
Amount: 50000

Expense added successfully!

-----------------------------------------

This task combines all concepts from Week 1:

✓ Variables
✓ Data Types
✓ Collections
✓ Conditional Statements
✓ Loops
✓ Functions
✓ File Handling
"""

from pathlib import Path

VALID_CATEGORIES = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]


def add_expense(expenses):
    category = input("Category: ")
    if category not in VALID_CATEGORIES:
        print("Invalid category!")
        return

    amount = int(input("Amount: "))
    expenses.append({
        "category": category,
        "amount": amount,
    })
    print("\nExpense added successfully!")


def show_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'No':<4}{'Category':<26}{'Amount'}\n")
    no = 1
    for expense in expenses:
        print(f"{no:<4}{expense['category']:<26}{expense['amount']}")
        no += 1


def calculate_total(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    total_expense = 0
    for expense in expenses:
        total_expense += expense["amount"]
    print(f"Total Expense: Rp{total_expense}")


def search_expense(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    category_input = input("Category: ")
    found_expenses = []
    for expense in expenses:
        if expense["category"].lower() == category_input.lower():
            found_expenses.append(expense)

    if found_expenses:
        for expense in found_expenses:
            print(f"{expense['category']} : Rp{expense['amount']}")
    else:
        print("Expense not found.")


def save_expenses(expenses):
    file_path = Path(__file__).resolve().parent.parent / "data" / "expenses.txt"
    with open(file_path, "w") as file:
        for expense in expenses:
            file.write(f"{expense['category']},{expense['amount']}\n")
    print("Expenses successfully saved.")


expenses = []

while True:
    print("\n========== Expense Tracker ==========\n")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expense")
    print("4. Search Expense")
    print("5. Save Expenses")
    print("6. Exit\n")

    choice = input("Choose: ")
    print()

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        show_expenses(expenses)
    elif choice == "3":
        calculate_total(expenses)
    elif choice == "4":
        search_expense(expenses)
    elif choice == "5":
        save_expenses(expenses)
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Please choose 1-6.")