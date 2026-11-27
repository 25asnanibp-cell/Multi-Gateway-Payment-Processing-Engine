# Assignment 2: Employee CRUD operations using a CSV file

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


def find(employees, emp_id):
    for emp in employees:
        if int(emp["emp_id"]) == emp_id:
            return emp
    return None


def get_id():
    while True:
        try:
            return int(input("Employee ID: "))
        except ValueError:
            print("ID must be a number")


def get_text(field, old=""):
    while True:
        # pressing Enter keeps the old value, if there is one
        value = input(f"{field}: ").strip() or old
        if value:
            return value
        print("This cannot be empty")


def get_salary(old=""):
    while True:
        value = input("Salary: ").strip() or old
        try:
            if 0 <= float(value) < float("inf"):
                return float(value)
        except ValueError:
            pass
        print("Enter a valid salary")


def show(emp):
    print(" | ".join(f"{key}: {emp[key]}" for key in COLUMNS))


def main():
    save(load())  # creates the file on the first run

    while True:
        print("\n1.Add  2.View all  3.Search  4.Update  5.Delete  6.Exit")
        choice = input("Choice: ").strip()

        if choice == "6":
            print("Thank you")
            break

        if choice not in ["1", "2", "3", "4", "5"]:
            print("Invalid choice")
            continue

        employees = load()

        if choice == "2":
            if not employees:
                print("No records found")
            for emp in employees:
                show(emp)
            continue

        emp_id = get_id()
        emp = find(employees, emp_id)

        if choice == "1":
            if emp:
                print("This ID already exists")
                continue
            employees.append({"emp_id": emp_id, "name": get_text("Name"),
                              "department": get_text("Department"),
                              "salary": get_salary()})
            save(employees)
            print("Employee added")

        elif not emp:
            print("Employee not found")

        elif choice == "3":
            show(emp)

        elif choice == "4":
            print("Press Enter to keep the old value")
            emp["name"] = get_text("Name", emp["name"])
            emp["department"] = get_text("Department", emp["department"])
            emp["salary"] = get_salary(emp["salary"])
            save(employees)
            print("Employee updated")

        elif choice == "5":
            employees.remove(emp)
            save(employees)
            print("Employee deleted")


if __name__ == "__main__":
    main()
