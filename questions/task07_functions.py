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
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['category']} - Rp{expense['amount']}")

def calculate_total(expenses):
    total = sum(expense["amount"] for expense in expenses)
    return total

def highest_expense(expenses):
    return max(expenses, key=lambda x: x["amount"])

show_expenses(expenses)
total = calculate_total(expenses)
print(f"Total Expense: Rp{total}")
highest = highest_expense(expenses)
print("Highest Expense")