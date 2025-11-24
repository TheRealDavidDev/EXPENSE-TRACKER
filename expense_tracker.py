import math
import json

print("=== Expense Tracker by David Toru ===")


def save_expense(datas):
    """Save expenses and total amount to a JSON file."""
    with open("expenses_transaction.json", "w") as file:
        json.dump(datas, file)
    print("✅ File saved successfully!")


def load_expense():
    """Load saved expenses from the JSON file."""
    try:
        with open("expenses_transaction.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        # If no file yet, start fresh
        return {"expenses": [], "total": 0}
    except json.JSONDecodeError:
        print("⚠️ File loading error — please wait and try again.")
        return {"expenses": [], "total": 0}


def add_expense(expense_transaction):
    """Add a new expense and update the total."""
    name = input("Enter the name of the expense: ")
    amount = input("Enter the amount of the expense: ")

    try:
        amount = float(amount)
        expense_transaction["expenses"].append({
            "expense_name": name,
            "expense_amount": amount
        })

        total = sum(i["expense_amount"] for i in expense_transaction["expenses"])
        expense_transaction["total"] = total

        print(f"✅ Successfully added {name} - ₦{amount}")
        save_expense(expense_transaction)

    except ValueError:
        print("⚠️ Please enter a valid number for the amount.")


def view_expense(expense_transaction):
    """View all recorded expenses."""
    print("\n=== Display All Expenses ===")
    if len(expense_transaction["expenses"]) == 0:
        print("No expenses recorded yet.")
    else:
        for i, expense in enumerate(expense_transaction["expenses"], start=1):
            print(f"{i}. {expense['expense_name']} - ₦{expense['expense_amount']}")
        print(f"\n💰 Total so far: ₦{expense_transaction['total']}")


def total_expense(expense_transaction):
    """Show the total expense."""
    total = expense_transaction["total"]
    print(f"\n💰 The total expense is: ₦{total}")


def main():
    expense_transaction = load_expense()

    while True:
        print("\n*** WELCOME TO EXPENSE TRACKER ***")
        print("1) Add Expense")
        print("2) View Transactions")
        print("3) See Total Expense")
        print("4) Exit")

        choice = input("Choose an option (1–4): ")

        if choice == "1":
            add_expense(expense_transaction)
        elif choice == "2":
            view_expense(expense_transaction)
        elif choice == "3":
            total_expense(expense_transaction)
        elif choice == "4":
            print("👋 Goodbye, thank you for using Expense Tracker!")
            break
        else:
            print("⚠️ Invalid choice. Please choose between 1 and 4.")


if __name__ == "__main__":
    main()
