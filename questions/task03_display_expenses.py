"""
=========================================
Task 3 - Display Expenses
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Display all expenses in a readable format.

Expected output:

No  Category                  Amount

1   Food and Beverage         50000
2   Transportation            20000
3   Entertainment            100000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below
display_format = "{:<3} {:<25} {:>10}"
print(display_format.format("No", "Category", "Amount"))
i = 1
for expense in expenses:
    print(display_format.format(i, expense["category"], expense["amount"]))
    i += 1
