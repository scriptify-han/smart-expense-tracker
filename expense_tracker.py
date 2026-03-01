import json
import os
from datetime import datetime

FILENAME = "expenses.json"

# Load existing data
def load_data():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            return json.load(file)
    return []

# Save data
def save_data(data):
    with open(FILENAME, "w") as file:
        json.dump(data, file, indent=4)

# Add expense
def add_expense(data):
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Travel/Bills/etc): ")
    description = input("Enter description: ")
    date = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }

    data.append(expense)
    save_data(data)
    print("✅ Expense added successfully!\n")

# Show summary
def show_summary(data):
    total = 0
    category_totals = {}

    for expense in data:
        total += expense["amount"]
        category = expense["category"]
        category_totals[category] = category_totals.get(category, 0) + expense["amount"]

    print("\n--- Expense Summary ---")
    print(f"Total Spending: ₹{total}")

    for category, amount in category_totals.items():
        print(f"{category}: ₹{amount}")

        if amount > 5000:  # Overspending warning
            print(f"⚠ Warning: High spending in {category}!")

    print()

# Main menu
def main():
    data = load_data()

    while True:
        print("1. Add Expense")
        print("2. Show Summary")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(data)
        elif choice == "2":
            show_summary(data)
        elif choice == "3":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()