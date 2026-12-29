import sqlite3


def student_expenses():
    print("\n=====Student Expences=====")


# 1. Connect to the database (creates expenses.db automatically)
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# 2. Create the table (only runs if it doesn't exist yet)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount REAL,
        category TEXT,
        description TEXT
    )
""")
conn.commit()


def add_expense():
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
        except ValueError:
            print("Please enter a valid number.")
            continue

        category = input("Enter category (e.g., Food, Travel): ").strip().title()
        if not category:
            category = "Other"

        description = input("Enter description: ").strip()

        # Save the row safely using ? blanks
        cursor.execute(
            "INSERT INTO expenses (amount, category, description) VALUES (?, ?, ?)",
            (amount, category, description),
        )
        conn.commit()
        print("Expense saved!\n")

        choice = input("\nAdd another expenses? (yes/no): \t").strip().lower()
        if choice == "no":
            break
        elif choice == "yes":
            continue
        else:
            print("Invalid choice!!!")


def view_expenses():
    # Read all saved expenses
    cursor.execute("SELECT id, amount, category, description FROM expenses")
    rows = cursor.fetchall()

    if not rows:
        print("\nNo expenses saved yet.\n")
        return False

    print("\n===== All Expenses =====")
    for row in rows:
        note = row[3] or "-"
        print(f"ID: {row[0]} | Amount: {row[1]:.2f} | Category: {row[2]} | Note: {note}")

    # Total using SQL SUM()
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]
    print(f"\nTotal Expenses: {total:.2f}")

    # Category-wise total using SQL GROUP BY
    print("\n===== Category Wise Total =====")
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    for cat, cat_total in cursor.fetchall():
        print(f"{cat}: {cat_total:.2f}")
    print()
    return True


def delete_expense():
    if not view_expenses():
        return

    try:
        expense_id = int(input("Enter ID to delete: "))
    except ValueError:
        print("Invalid ID.\n")
        return

    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()

    if cursor.rowcount > 0:
        print("Expense deleted!\n")
    else:
        print("No expense found with that ID.\n")


# Main Menu
student_expenses()

while True:
    print("===== Student Expense Manager =====")
    print("1. Add Expense")
    print("2. View All Expenses & Totals")
    print("3. Delete an Expense")
    print("4. Exit")

    choice = input("Choose (1-4): ").strip()

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        delete_expense()
    elif choice == "4":
        print("Goodbye! Your data is saved in expenses.db.")
        break
    else:
        print("Please choose a number from 1 to 4.\n")

conn.close()
