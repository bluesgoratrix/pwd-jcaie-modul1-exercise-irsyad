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

search_category = input("Enter a category: ")
expected_output = []
for expense in expenses:
    if expense["category"].lower() == search_category.lower():
        expected_output.append(f"{expense['category']} : Rp{expense['amount']}")


if expected_output:
    for output in expected_output:
        print(output)
else:
    print("Expense not found.")