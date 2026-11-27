# Assignment 3: Employee CRUD operations using a database (SQLite)

import sqlite3

conn = sqlite3.connect("employee.db")
conn.execute("""CREATE TABLE IF NOT EXISTS employee (
    emp_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL)""")


# runs a query, saves any changes and returns the rows
# the ? placeholders protect against SQL injection
def run(query, values=()):
    with conn:
        return conn.execute(query, values).fetchall()


def ask(field, check=bool, old=""):
    while True:
        # pressing Enter keeps the old value, if there is one
        value = input(f"{field}: ").strip() or old
        if check(value):
            return value
        print("Invalid input")


def is_salary(value):
    try:
        return 0 <= float(value) < float("inf")
    except ValueError:
        return False


while True:
    choice = input("\n1.Add 2.View 3.Search 4.Update 5.Delete 6.Exit: ").strip()

    if choice == "6":
        break
    elif choice == "2":
        rows = run("SELECT * FROM employee ORDER BY emp_id")
        print(*rows or ["No records found"], sep="\n")
    elif choice in ["1", "3", "4", "5"]:
        emp_id = int(ask("Employee ID", str.isdecimal))
        rows = run("SELECT * FROM employee WHERE emp_id = ?", (emp_id,))

        if choice == "1" and rows:
            print("This ID already exists")
        elif choice == "1":
            run("INSERT INTO employee VALUES (?, ?, ?, ?)",
                (emp_id, ask("Name"), ask("Department"),
                 float(ask("Salary", is_salary))))
            print("Employee added")
        elif not rows:
            print("Employee not found")
        elif choice == "3":
            print(rows[0])
        elif choice == "4":
            print("Press Enter to keep the old value")
            _, name, department, salary = rows[0]
            run("UPDATE employee SET name = ?, department = ?, salary = ? WHERE emp_id = ?",
                (ask("Name", old=name), ask("Department", old=department),
                 float(ask("Salary", is_salary, salary)), emp_id))
            print("Employee updated")
        else:
            run("DELETE FROM employee WHERE emp_id = ?", (emp_id,))
            print("Employee deleted")
    else:
        print("Invalid choice")

conn.close()
