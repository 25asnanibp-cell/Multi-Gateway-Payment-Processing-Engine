# Assignment 4: Employee CRUD operations on a database using pandas

import sqlite3

import pandas as pd

conn = sqlite3.connect("employee_pandas.db")
conn.execute("""CREATE TABLE IF NOT EXISTS employee (
    emp_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL)""")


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


def save(df):
    # replace the old rows with the updated data
    with conn:
        conn.execute("DELETE FROM employee")
        df.to_sql("employee", conn, if_exists="append", index=False)


while True:
    choice = input("\n1.Add 2.View 3.Search 4.Update 5.Delete 6.Exit: ").strip()
    df = pd.read_sql("SELECT * FROM employee ORDER BY emp_id", conn)

    if choice == "6":
        break
    elif choice == "2":
        print("No records found" if df.empty else df.to_string(index=False))
    elif choice in ["1", "3", "4", "5"]:
        emp_id = int(ask("Employee ID", str.isdecimal))
        row = df["emp_id"] == emp_id  # True for the matching employee

        if choice == "1" and row.any():
            print("This ID already exists")
        elif choice == "1":
            new_emp = {"emp_id": emp_id, "name": ask("Name"),
                       "department": ask("Department"),
                       "salary": float(ask("Salary", is_salary))}
            pd.DataFrame([new_emp]).to_sql(
                "employee", conn, if_exists="append", index=False)
            print("Employee added")
        elif not row.any():
            print("Employee not found")
        elif choice == "3":
            print(df[row].to_string(index=False))
        elif choice == "4":
            print("Press Enter to keep the old value")
            old = df[row].iloc[0]
            df.loc[row, "name"] = ask("Name", old=old["name"])
            df.loc[row, "department"] = ask("Department", old=old["department"])
            df.loc[row, "salary"] = float(ask("Salary", is_salary, old["salary"]))
            save(df)
            print("Employee updated")
        else:
            save(df[~row])
            print("Employee deleted")
    else:
        print("Invalid choice")

conn.close()
