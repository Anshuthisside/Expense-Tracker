
expenses = []

def add_expense():
    item = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    expenses.append([item, amount])

    print("Expense added successfully!\n")


def view_expenses():
    if not expenses:
        print("No expenses found!\n")
        return

    total = 0

    print("\n--- Expense List ---")

    for item, amount in expenses:
        print(f"{item} : Rs.{amount}")
        total += amount

    print(f"\nTotal Expense: Rs.{total}\n")


def menu():
    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid choice!\n")


menu()