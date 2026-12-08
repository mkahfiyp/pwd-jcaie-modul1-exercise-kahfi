"""
=========================================
Task 6 - Search Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
    {"category": "Food and Beverage", "amount": 30000},
]

Ask the user to enter a category.

Display all matching expenses.

Example:

Input:
Food and Beverage

Output:

Food and Beverage : Rp50000
Food and Beverage : Rp30000

If no expense is found, display:

Expense not found.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
    {"category": "Food and Beverage", "amount": 30000},
]

# Write your solution below
category_input = input("Masukkan kategori pengeluaran: ")
found_expenses = []
for expense in expenses:
    if (expense["category"].lower() == category_input.lower()):
        found_expenses.append(expense)

if (found_expenses):
    for expense in found_expenses:
        print(f"{expense['category']} : Rp{expense['amount']}")
else:
    print("Expense not found.")