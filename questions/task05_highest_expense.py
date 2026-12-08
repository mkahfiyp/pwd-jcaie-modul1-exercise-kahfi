"""
=========================================
Task 5 - Highest Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Find the expense with the highest amount.

Expected output:

Highest Expense

Category : Entertainment
Amount   : Rp100000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below
highest_expense = expenses[0]
for expense in expenses:
    if (expense["amount"] > highest_expense["amount"]):
        highest_expense = expense

print("Highest Expense\n")
print(f"Category : {highest_expense['category']}")
print(f"Amount   : Rp{highest_expense['amount']}")