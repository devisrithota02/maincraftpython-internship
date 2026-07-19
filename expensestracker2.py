import csv
import os

filename = "expenses.csv"

# Create CSV file if not exists
if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])

while True:
    print("\n===== Expense Tracker 2.0 =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search by Category")
    print("4. Total Spent per Category")
    print("5. Monthly Spending")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        date = input("Enter Date (YYYY-MM-DD): ")
        category = input("Enter Category (Food/Travel/Shopping): ")
        amount = float(input("Enter Amount: "))
        description = input("Enter Description: ")

        with open(filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, category, amount, description])

        print("Expense Added Successfully!")

    elif choice == "2":
        with open(filename, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)

    elif choice == "3":
        search = input("Enter Category to Search: ").lower()

        with open(filename, "r") as file:
            reader = csv.reader(file)
            next(reader)

            found = False
            for row in reader:
                if row[1].lower() == search:
                    print(row)
                    found = True

            if not found:
                print("No Expenses Found.")

    elif choice == "4":
        totals = {}

        with open(filename, "r") as file:
            reader = csv.reader(file)
            next(reader)

            for row in reader:
                category = row[1]
                amount = float(row[2])

                if category in totals:
                    totals[category] += amount
                else:
                    totals[category] = amount

        print("\nTotal Spent Per Category")
        for category, total in totals.items():
            print(category, ":", total)

    elif choice == "5":
        month = input("Enter Month (YYYY-MM): ")
        total = 0

        with open(filename, "r") as file:
            reader = csv.reader(file)
            next(reader)

            for row in reader:
                if row[0].startswith(month):
                    total += float(row[2])

        print("Total Spending in", month, "=", total)

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")