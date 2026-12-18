# Student Expense Manager

A beginner-friendly Python console project for recording student expenses, viewing saved entries, calculating total spending, and summarising expenses by category.

This project is designed as a learning exercise. It started as a list-and-dictionary console script and has been upgraded to use Python's built-in **SQLite** database (`sqlite3`), demonstrating how Python and SQL can work together in a small, practical application.

## Features

- Add an expense with an amount, category, and description (with input validation for positive numbers).
- Store expenses permanently in a local SQLite database (`expenses.db`) so records remain saved after closing the program.
- Display all recorded expenses with their unique IDs.
- Calculate the total amount spent using SQL `SUM()`.
- Calculate category-wise spending using SQL `GROUP BY` (with normalised category names so `food` and `Food` group together).
- Delete saved expenses safely by ID.
- Clean repository setup using `.gitignore` to keep `expenses.db` and `__pycache__/` out of Git.

## Requirements

- Python 3
- A code editor or terminal

No external Python packages are required (`sqlite3` comes built into Python).

## How to run

1. Clone or download this repository (containing `project.py`).

2. Open a terminal in the `student-expense-manager` folder.

3. Run:

   ```bash
   python project.py
   ```

   On some Windows installations, use:

   ```bash
   py project.py
   ```

`expenses.db` is created automatically the first time you run the program.

## Menu options

```text
===== Student Expense Manager =====
1. Add Expense
2. View All Expenses & Totals
3. Delete an Expense
4. Exit
```

## How the data is stored

Instead of storing expenses in a temporary Python list, each expense is saved as a row in an SQLite table named `expenses` inside `expenses.db`:

```sql
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    description TEXT
)
```

For example:

| id | amount | category | description |
| --- | --- | --- | --- |
| 1 | 100.0 | Food | Lunch |
| 2 | 50.0 | Travel | Bus fare |
| 3 | 80.0 | Food | Snacks |

Because the file lives on disk (and is ignored by Git via `.gitignore`), your personal expense history stays saved between runs without being uploaded to GitHub.

## Main functions

| Function | Purpose |
| --- | --- |
| `add_expense()` | Validates user input (positive `float` amount, normalised category, optional description) and inserts a new row into SQLite. |
| `view_expenses()` | Reads all saved expenses, prints each record with its ID, calculates the overall total, and prints the category-wise summary. |
| `delete_expense()` | Displays current expenses, asks for an ID, deletes the matching row from SQLite, and confirms whether the deletion succeeded. |

### Total calculation

The total is calculated directly in SQLite using `SUM()`:

```python
cursor.execute("SELECT SUM(amount) FROM expenses")
total = cursor.fetchone()[0]
print(f"\nTotal Expenses: {total:.2f}")
```

### Category-wise calculation

Category totals are grouped in SQLite using `GROUP BY`:

```python
cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
for cat, cat_total in cursor.fetchall():
    print(f"{cat}: {cat_total:.2f}")
```

## Concepts practised

- Variables and user input
- Type conversion with `float()` and `int()`
- Error handling with `try` and `except ValueError`
- String cleaning with `.strip()` and `.title()`
- `while` and `for` loops
- `if`, `elif`, and `else`
- `break`, `continue`, and function return values (`True` / `False`)
- SQLite connections and cursors (`sqlite3`)
- SQL commands (`CREATE TABLE`, `INSERT`, `SELECT`, `DELETE`)
- SQL aggregation (`SUM()` and `GROUP BY`)
- Parameterised queries using `?` placeholders
- Version control hygiene with `.gitignore` (`expenses.db`, `__pycache__/`)

## Important programming lessons

1. **Commit your database changes.** In SQLite, `INSERT` and `DELETE` queries are not permanently saved until you call `conn.commit()`. Always call `conn.close()` when exiting the program.
2. **Use parameterised queries (`?` placeholders).** Pass user values separately as a tuple instead of putting variables directly inside SQL strings—this prevents syntax errors and protects against SQL injection.
3. **Validate user input before saving.** Combining `try`/`except ValueError` with a check for `amount <= 0` prevents crashes and invalid entries.
4. **Normalise categories consistently.** Calling `.strip().title()` ensures `"food"`, `"Food"`, and `" FOOD "` are grouped under the same `Food` category instead of creating duplicates.
5. **Check `cursor.rowcount` after deleting.** Checking whether a row was actually affected lets you inform the user when an ID does not exist instead of always printing `"Expense deleted!"`.

## Suggested improvements

*(Already completed from earlier versions: positive-number validation, invalid numeric input handling, case-insensitive category grouping, deleting expenses, and persistent storage via SQLite.)*

Next steps for extending the project:

- Add an **edit/update** option (`UPDATE expenses SET ... WHERE id = ?`) for full CRUD support.
- Add an option to search or filter expenses by category.
- Add dates to expenses and show daily or monthly summaries.
- Split database logic into a separate `database.py` file to separate storage logic from the CLI menu.

## Example test data

Try entering these three expenses:

| Amount | Category | Description |
| --- | --- | --- |
| 100 | Food | Lunch |
| 50 | Travel | Bus fare |
| 80 | Food | Snacks |

Expected results:

- Total expenses: `230.00`
- Food: `180.00`
- Travel: `50.00`

## About this project and AI assistance

This project was built as a learning exercise by a beginner Python programmer. An AI assistant was used for explanations, debugging guidance, and feedback during development. The goal is to understand the code rather than simply copy a solution.

If you share or publish this project, keep improving it, test your changes, and make sure you can explain each function and line of logic yourself.

## For fellow beginners

You do not need to write every line without help to be a real programmer. Using documentation, asking questions, learning from examples, and getting feedback are normal parts of software development. What matters is that you understand the decisions in your code, test it, and gradually become more independent.
