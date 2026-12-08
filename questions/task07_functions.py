"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below
def show_expenses(expenses):
    print(f"{'No':<4}{'Category':<26}{'Amount'}\n")
    no = 1
    for expense in expenses:
        print(f"{no:<4}{expense['category']:<26}{expense['amount']}")
        no += 1

def calculate_total(expenses):
    total_expense = 0
    for expense in expenses:
        total_expense += expense["amount"]
    print(f"Total expense: Rp{total_expense}")

def highest_expense(expenses):
    highest_expense = expenses[0]
    for expense in expenses:
        if (expense["amount"] > highest_expense["amount"]):
            highest_expense = expense
    print("Highest expense\n")
    print(f"Category : {highest_expense['category']}")
    print(f"Amount   : Rp{highest_expense['amount']}")

show_expenses(expenses)
print("========================================")
calculate_total(expenses)
print("========================================")
highest_expense(expenses)