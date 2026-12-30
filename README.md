# Student Expense Manager

A CLI expense tracker built with **Python** and **SQLite** (`sqlite3`), upgraded from an earlier list-and-dictionary script so records stay saved between runs. The repo also includes **HTML** and **CSS** files for the dark-themed portfolio presentation.

## Features

- Add expenses (amount, category, description) with positive-number validation
- Persistent local storage in `expenses.db`
- View all entries with IDs, total spending (`SUM()`), and category totals (`GROUP BY`, normalised so `food` and `Food` match)
- Delete entries by ID
- `.gitignore` excludes `expenses.db` and `__pycache__/`

## Requirements

- Python 3 (uses built-in `sqlite3`, no extra installs)
- Browser, terminal, or code editor (for the HTML/CSS portfolio view)

## How to run

```bash
git clone [https://github.com/sanketthakor25/student-expense-manager.git](https://github.com/sanketthakor25/student-expense-manager.git)
cd student-expense-manager
python project.py
```

On some Windows setups, use `py project.py`. `expenses.db` is created automatically on first run.

## Menu options

```text
===== Student Expense Manager =====
1. Add Expense
2. View All Expenses & Totals
3. Delete an Expense
4. Exit
```

## How the data is stored

Records live in `expenses.db` under the `expenses` table:

```sql
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    description TEXT
)
```

| id | amount | category | description |
| --- | --- | --- | --- |
| 1 | 100.0 | Food | Lunch |
| 2 | 50.0 | Travel | Bus fare |
| 3 | 80.0 | Food | Snacks |

## Main functions

| Function | Purpose |
| --- | --- |
| `add_expense()` | Validates input and inserts a row into `expenses`. |
| `view_expenses()` | Prints rows with IDs, `SUM(amount)` total, and `GROUP BY category` breakdown. |
| `delete_expense()` | Deletes a row by ID and checks `cursor.rowcount`. |

```python
cursor.execute("SELECT SUM(amount) FROM expenses")
total = cursor.fetchone()[0]

cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
```

## Concepts practised

- Input validation (`try`/`except ValueError`), `.strip().title()`, loops, conditionals
- SQLite `CREATE TABLE`, `INSERT`, `SELECT`, `DELETE`, `SUM()`, `GROUP BY`, and `?` parameterised queries
- HTML structure and CSS styling (layout, cards, tables, responsive dark theme)
- Git hygiene with `.gitignore`

## Important programming lessons

1. Call `conn.commit()` after writes and `conn.close()` on exit.
2. Use `?` placeholders instead of string interpolation in SQL.
3. Reject non-positive or non-numeric amounts before inserting.
4. Normalise category strings (`.strip().title()`) to avoid duplicate groups.
5. Check `cursor.rowcount` so missing IDs report clearly.

## Suggested improvements

- Add an **edit/update** option (`UPDATE expenses SET ... WHERE id = ?`)
- Filter expenses by category or date range
- Move SQL helpers into `database.py`

## Example test data

Inputs: `(100, Food, Lunch)`, `(50, Travel, Bus fare)`, `(80, Food, Snacks)` → Total: `230.00` (`Food`: `180.00`, `Travel`: `50.00`).

## About this project and AI assistance

Built as a learning project with AI help for explanations and debugging; I can walk through each function and query myself.

## For fellow beginners

Use docs and tools to learn, test every change, and make sure you understand the code you commit.
