import json
import os

FILE = "expenses.json"

def load_expenses():
    with open(FILE, "r")as f:
        return json.load(f)
    
def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses,f,indent=4)

def add_expense():
    amount=float(input("Enter the amount: "))
    category=input("Enter the category: ")
    description=input("Enter the description:")
    expense = {"amount": amount, "category": category, "description": description}
    expenses = load_expenses()
    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully!")

def view_expenses():
    expense = load_expenses()

    if len(expense)==0:
        print("No expense found!")
        return
    print("\n--- All expenses ---")
    for i, expense in enumerate(expense,start=1):
        print(f"{i}. {expense['category'].upper()} | {expense['amount']} | {expense['description']}")
    print("-------------------\n")

def total_expenses():
    expenses = load_expenses()

    if len(expenses)==0:
        print("No expense found!")
        return
    total=sum(expense["amount"]for expense in expenses)
    print(f"\n$ Total spent: {total}")

def view_by_category():
    expense = load_expenses()
    category = input("Enter category to filter (food/transports/shopping/other): ")

    filtered = [e for e in expense if e["category"].lower()==category.lower()]

    if len(filtered)==0:
        print(f"No expenses found for category: {category}")
        return
    print(f"\n--- Expenses for {category.upper()} ---")
    for i,expense in enumerate(filtered,1):
        print(f"{i}. {expense['amount']} | {expense['description']}")

    total = sum(e["amount"] for e in filtered)
    print(f"Total: {total}")
    print("----------------------\n")

def main():
    while True:
        print("\n===== Expense tracker =====")
        print("1. Add expenses")
        print("2. View all expenses")
        print("3. View total spent")
        print("4. View by category")
        print("5. Exit")

        choice = input("Enter your choice(1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            view_by_category()
        elif choice =="5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1-5")
main()