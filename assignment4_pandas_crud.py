# Assignment 4: Employee CRUD operations on a database using pandas

import sqlite3

import pandas as pd


def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS employee (
            emp_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            salary REAL NOT NULL
        )
    """)
    conn.commit()


def read_table(conn):
    return pd.read_sql("SELECT * FROM employee ORDER BY emp_id", conn)


def save_table(conn, df):
    # remove the old rows and insert the updated data
    with conn:
        conn.execute("DELETE FROM employee")
        df.to_sql("employee", conn, if_exists="append", index=False)


def get_id():
    while True:
        try:
            return int(input("Enter employee id: "))
        except ValueError:
            print("ID must be a number")


def get_text(message):
    text = input(message).strip()
    while text == "":
        print("This cannot be empty")
        text = input(message).strip()
    return text


def get_salary(message, can_skip=False):
    while True:
        value = input(message).strip()
        if value == "" and can_skip:
            return None
        try:
            salary = float(value)
            if 0 <= salary < float("inf"):
                return salary
        except ValueError:
            pass
        print("Enter a valid salary")


def add_employee(conn):
    emp_id = get_id()
    if emp_id in read_table(conn)["emp_id"].values:
        print("This ID already exists")
        return

    new_emp = pd.DataFrame([{
        "emp_id": emp_id,
        "name": get_text("Enter name: "),
        "department": get_text("Enter department: "),
        "salary": get_salary("Enter salary: ")
    }])
    new_emp.to_sql("employee", conn, if_exists="append", index=False)
    print("Employee added")


def view_employees(conn):
    df = read_table(conn)
    if df.empty:
        print("No records found")
    else:
        print(df.to_string(index=False))


def search_employee(conn):
    df = read_table(conn)
    result = df[df["emp_id"] == get_id()]
    if result.empty:
        print("Employee not found")
    else:
        print(result.to_string(index=False))


def update_employee(conn):
    df = read_table(conn)
    emp_id = get_id()
    if emp_id not in df["emp_id"].values:
        print("Employee not found")
        return

    print("Press Enter to keep the old value")
    name = input("Enter new name: ").strip()
    department = input("Enter new department: ").strip()
    salary = get_salary("Enter new salary: ", can_skip=True)

    row = df["emp_id"] == emp_id
    if name:
        df.loc[row, "name"] = name
    if department:
        df.loc[row, "department"] = department
    if salary is not None:
        df.loc[row, "salary"] = salary

    save_table(conn, df)
    print("Employee updated")


def delete_employee(conn):
    df = read_table(conn)
    emp_id = get_id()
    if emp_id not in df["emp_id"].values:
        print("Employee not found")
        return

    save_table(conn, df[df["emp_id"] != emp_id])
    print("Employee deleted")


def main():
    conn = sqlite3.connect("employee_pandas.db")
    create_table(conn)

    while True:
        print("\n--- Employee Menu (Pandas) ---")
        print("1. Add")
        print("2. View all")
        print("3. Search")
        print("4. Update")
        print("5. Delete")
        print("6. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_employee(conn)
        elif choice == "2":
            view_employees(conn)
        elif choice == "3":
            search_employee(conn)
        elif choice == "4":
            update_employee(conn)
        elif choice == "5":
            delete_employee(conn)
        elif choice == "6":
            conn.close()
            print("Thank you")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
