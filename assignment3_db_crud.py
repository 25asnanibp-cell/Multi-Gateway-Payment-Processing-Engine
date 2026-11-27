# Assignment 3: Employee CRUD operations using a database (SQLite)

import sqlite3


class EmployeeDB:
    def __init__(self):
        self.conn = sqlite3.connect("employee.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS employee (
                emp_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                salary REAL NOT NULL
            )
        """)
        self.conn.commit()

    def read_all(self):
        self.cursor.execute("SELECT * FROM employee ORDER BY emp_id")
        return self.cursor.fetchall()

    def search(self, emp_id):
        self.cursor.execute("SELECT * FROM employee WHERE emp_id = ?", (emp_id,))
        return self.cursor.fetchone()

    def add(self, emp_id, name, department, salary):
        # ? placeholders protect the query from SQL injection
        self.cursor.execute("INSERT INTO employee VALUES (?, ?, ?, ?)",
                            (emp_id, name, department, salary))
        self.conn.commit()

    def update(self, emp_id, name, department, salary):
        old = self.search(emp_id)

        # if nothing is entered, keep the old value
        name = name or old[1]
        department = department or old[2]
        if salary is None:
            salary = old[3]

        self.cursor.execute(
            "UPDATE employee SET name = ?, department = ?, salary = ? WHERE emp_id = ?",
            (name, department, salary, emp_id))
        self.conn.commit()

    def delete(self, emp_id):
        self.cursor.execute("DELETE FROM employee WHERE emp_id = ?", (emp_id,))
        self.conn.commit()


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


def show(emp):
    emp_id, name, department, salary = emp
    print(f"ID: {emp_id} | Name: {name} | "
          f"Department: {department} | Salary: {salary}")


def main():
    obj = EmployeeDB()

    while True:
        print("\n--- Employee Menu (Database) ---")
        print("1. Add")
        print("2. View all")
        print("3. Search")
        print("4. Update")
        print("5. Delete")
        print("6. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            emp_id = get_id()
            if obj.search(emp_id):
                print("This ID already exists")
            else:
                name = get_text("Enter name: ")
                department = get_text("Enter department: ")
                salary = get_salary("Enter salary: ")
                obj.add(emp_id, name, department, salary)
                print("Employee added")

        elif choice == "2":
            data = obj.read_all()
            if not data:
                print("No records found")
            for emp in data:
                show(emp)

        elif choice == "3":
            emp = obj.search(get_id())
            if emp:
                show(emp)
            else:
                print("Employee not found")

        elif choice == "4":
            emp_id = get_id()
            if obj.search(emp_id):
                print("Press Enter to keep the old value")
                name = input("Enter new name: ").strip()
                department = input("Enter new department: ").strip()
                salary = get_salary("Enter new salary: ", can_skip=True)
                obj.update(emp_id, name, department, salary)
                print("Employee updated")
            else:
                print("Employee not found")

        elif choice == "5":
            emp_id = get_id()
            if obj.search(emp_id):
                obj.delete(emp_id)
                print("Employee deleted")
            else:
                print("Employee not found")

        elif choice == "6":
            obj.conn.close()
            print("Thank you")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
