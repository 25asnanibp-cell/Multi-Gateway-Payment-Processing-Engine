# Assignment 2: Employee CRUD operations using a CSV file

import csv
import os


class Employee:
    def __init__(self):
        self.file_name = "employee.csv"
        self.columns = ["emp_id", "name", "department", "salary"]

        # create the file with headings when running for the first time
        if not os.path.exists(self.file_name):
            self.write_file([])

    def read_file(self):
        with open(self.file_name, "r", newline="") as f:
            return list(csv.DictReader(f))

    def write_file(self, data):
        with open(self.file_name, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=self.columns)
            writer.writeheader()
            writer.writerows(data)

    def search(self, emp_id):
        for emp in self.read_file():
            if int(emp["emp_id"]) == emp_id:
                return emp
        return None

    def add(self, emp_id, name, department, salary):
        data = self.read_file()
        data.append({"emp_id": emp_id, "name": name,
                     "department": department, "salary": salary})
        self.write_file(data)

    def update(self, emp_id, name, department, salary):
        data = self.read_file()
        for emp in data:
            if int(emp["emp_id"]) == emp_id:
                # if nothing is entered, keep the old value
                if name:
                    emp["name"] = name
                if department:
                    emp["department"] = department
                if salary is not None:
                    emp["salary"] = salary
        self.write_file(data)

    def delete(self, emp_id):
        # keep every employee except the one to be deleted
        data = [emp for emp in self.read_file() if int(emp["emp_id"]) != emp_id]
        self.write_file(data)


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
    print(f"ID: {emp['emp_id']} | Name: {emp['name']} | "
          f"Department: {emp['department']} | Salary: {emp['salary']}")


def main():
    obj = Employee()

    while True:
        print("\n--- Employee Menu (CSV) ---")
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
            data = obj.read_file()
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
            print("Thank you")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
