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
#answer
expenses = []

def add_expense(expenses):
    categories = [
        "Food and Beverage",
        "Transportation",
        "Payment and Installation",
        "Entertainment",
        "Others"
    ]

    while True:
        category = input("Category: ").strip()

        # Mengecek apakah kategori valid
        if category.lower() in [c.lower() for c in categories]:
            # Menyamakan penulisan dengan pilihan kategori
            for c in categories:
                if category.lower() == c.lower():
                    category = c
                    break
            break
        else:
            print("Invalid category. Please choose from the available categories.")

    amount = int(input("Amount: "))

    expenses.append({
        "category": category,
        "amount": amount
    })

    print("Expense added successfully!")

def show_expenses(expenses):
    if not expenses:
        print("No expenses to show.")
        return
    for expense in expenses:
        print(f"{expense['category']}: {expense['amount']}")

def calculate_total(expenses):
    total = sum(expense['amount'] for expense in expenses)
    print(f"Total Expense: {total}")

def search_expense(expenses):
    search_category = input("Enter category to search: ")
    found_expenses = [expense for expense in expenses if expense['category'] == search_category]
    if not found_expenses:
        print("No expenses found for this category.")
        return
    for expense in found_expenses:
        print(f"{expense['category']}: {expense['amount']}")


def save_expenses(expenses):
    with open("C:\\Purwadikta\\Program\\W2MW (Exercise)\\pwd-jcaie-modul1-exercise\\data\\expenses.txt", "w") as file:
        for expense in expenses:
            file.write(f"{expense['category']},{expense['amount']}\n")
    print("Expenses successfully saved.")

while True:
    print("\n========== Expense Tracker ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expense")
    print("4. Search Expense")
    print("5. Save Expenses")
    print("6. Exit")

    choice = input("Choose: ")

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
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")

