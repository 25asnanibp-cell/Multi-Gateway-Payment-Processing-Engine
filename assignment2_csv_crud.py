# Assignment 2: Employee CRUD operations

import csv
import os

FILE = "employee.csv"
COLUMNS = ["emp_id", "name", "department", "salary"]


def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE, newline="") as f:
        return list(csv.DictReader(f))


def save(employees):
    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(employees)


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


save(load())  # creates the file on the first run

while True:
    choice = input("\n1.Add 2.View 3.Search 4.Update 5.Delete 6.Exit: ").strip()
    employees = load()

    if choice == "6":
        break
    elif choice == "2":
        print(*employees or ["No records found"], sep="\n")
    elif choice in ["1", "3", "4", "5"]:
        emp_id = str(int(ask("Employee ID", str.isdecimal)))
        emp = next((e for e in employees if e["emp_id"] == emp_id), None)

        if choice == "1" and emp:
            print("This ID already exists")
        elif choice == "1":
            employees.append({"emp_id": emp_id, "name": ask("Name"),
                              "department": ask("Department"),
                              "salary": ask("Salary", is_salary)})
            print("Employee added")
        elif not emp:
            print("Employee not found")
        elif choice == "3":
            print(emp)
        elif choice == "4":
            print("Press Enter to keep the old value")
            emp["name"] = ask("Name", old=emp["name"])
            emp["department"] = ask("Department", old=emp["department"])
            emp["salary"] = ask("Salary", is_salary, emp["salary"])
            print("Employee updated")
        else:
            employees.remove(emp)
            print("Employee deleted")

        save(employees)
    else:
        print("Invalid choice")
