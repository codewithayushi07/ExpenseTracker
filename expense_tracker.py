import csv
import os

FILE_NAME = "expenses.csv"


def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])


def add_expense():
    date = input("Enter Date (DD-MM-YYYY): ")
    category = input("Enter Category (Food, Travel, Shopping, etc.): ")
    amount = input("Enter Amount: ")
    description = input("Enter Description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("\nExpense Added Successfully!\n")


def view_expenses():
    print("\n========== Expense List ==========\n")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        data = list(reader)

        if len(data) == 1:
            print("No expenses found.\n")
            return

        for row in data:
            print("{:<15} {:<15} {:<10} {}".format(*row))

        print()


def total_expense():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += float(row["Amount"])

    print(f"\nTotal Expense: ₹{total:.2f}\n")


def main():
    initialize_file()

    while True:
        print("========== Expense Tracker ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Expense")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expense()

        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.\n")


if __name__ == "__main__":
    main()