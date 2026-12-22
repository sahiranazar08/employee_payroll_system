
import json
import os

from employee import create_employee

from payroll import (
    save_payroll_record,
    read_payroll_records,
    print_payslip,
    log_activity
)



# JSON file name
EMPLOYEE_FILE = "employees.json"


# Load employee data from JSON
def load_employees():

    if not os.path.exists(EMPLOYEE_FILE):
        save_employees([])
        return []

    try:
        with open(EMPLOYEE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("Employee JSON file is empty or invalid.")
        return []


# Save employee data into JSON
def save_employees(employees):

    with open(EMPLOYEE_FILE, "w", encoding="utf-8") as file:

        json.dump(employees, file, indent=4)


# Validate salary input
def get_positive_salary():

    while True:

        try:
            salary = float(input("Enter basic salary: "))

            if salary <= 0:
                print("Salary must be greater than zero.")
            else:
                return salary

        except ValueError:
            print("Please enter a valid number.")


# Display employee details using **kwargs
def display_employee_details(**details):

    print("\n------------------------------")

    for key, value in details.items():

        print(key.replace("_", " ").title(), ":", value)

    print("------------------------------")


# Add employee
def add_employee():

    employees = load_employees()

    print("\n--- ADD EMPLOYEE ---")

    employee_id = input("Enter Employee ID: ").strip()

    if not employee_id:
        print("Employee ID cannot be empty.")
        return

    for employee in employees:

        if employee["employee_id"].lower() == employee_id.lower():
            print("Employee ID already exists.")
            return

    name = input("Enter Name: ").strip()
    department = input("Enter Department: ").strip()
    designation = input("Enter Designation (Employee/Manager/Developer): ").strip().title()

    if not name or not department:
        print("Name and department cannot be empty.")
        return

    if designation not in ["Employee", "Manager", "Developer"]:
        print("Invalid designation.")
        return

    basic_salary = get_positive_salary()

    data = {
        "employee_id": employee_id,
        "name": name,
        "department": department,
        "designation": designation,
        "basic_salary": basic_salary
    }

    employee_object = create_employee(data)

    employees.append(employee_object.to_dict())

    save_employees(employees)

    log_activity("New employee added: " + employee_id)

    print("Employee added successfully!")


# View employees
def view_employees():

    employees = load_employees()

    if not employees:
        print("No employee records found.")
        return

    print("\n--- EMPLOYEE RECORDS ---")

    for employee in employees:

        display_employee_details(**employee)


# Update employee salary
def update_employee():

    employees = load_employees()

    employee_id = input("Enter Employee ID to update: ").strip()

    for employee in employees:

        if employee["employee_id"].lower() == employee_id.lower():

            print("Employee found:", employee["name"])

            new_salary = get_positive_salary()

            employee["basic_salary"] = new_salary

            save_employees(employees)

            log_activity("Employee salary updated: " + employee_id)

            print("Salary updated successfully!")

            return

    print("Employee not found.")


# Delete employee
def delete_employee():

    employees = load_employees()

    employee_id = input("Enter Employee ID to delete: ").strip()

    updated_employees = [
        employee for employee in employees
        if employee["employee_id"].lower() != employee_id.lower()
    ]

    if len(updated_employees) == len(employees):

        print("Employee not found.")

    else:

        save_employees(updated_employees)

        log_activity("Employee deleted: " + employee_id)

        print("Employee deleted successfully!")


# Generate payslip
def generate_payslip():

    employees = load_employees()

    employee_id = input("Enter Employee ID: ").strip()

    for record in employees:

        if record["employee_id"].lower() == employee_id.lower():

            employee = create_employee(record)

            month = input("Enter payroll month (example: December 2026): ").strip()

            if not month:
                print("Month cannot be empty.")
                return

            salary = employee.calculate_salary()

            print_payslip(employee, salary, month)

            save_payroll_record(employee, salary, month)

            log_activity("Payslip generated for: " + employee_id)

            print("\nPayroll record saved to CSV!")

            return

    print("Employee not found.")


# View salary records
def view_payroll():

    try:

        records = read_payroll_records()

        if not records:
            print("No payroll records found.")
            return

        print("\n--- PAYROLL RECORDS ---")

        for record in records:

            print("\nEmployee:", record["Name"])
            print("Month:", record["Month"])
            print("Gross Salary:", record["Gross Salary"])
            print("Net Salary:", record["Net Salary"])

    except FileNotFoundError:

        print("Payroll file does not exist yet.")


# Sort employees by salary using lambda
def sort_employees():

    employees = load_employees()

    if not employees:
        print("No employees to sort.")
        return

    sorted_employees = sorted(
        employees,
        key=lambda employee: float(employee["basic_salary"]),
        reverse=True
    )

    print("\n--- EMPLOYEES SORTED BY SALARY ---")

    for employee in sorted_employees:

        print(
            employee["name"],
            "- Rs.",
            employee["basic_salary"]
        )


# Main menu
def main():

    while True:

        print("\n================================")
        print(" EMPLOYEE PAYROLL MANAGEMENT ")
        print("================================")

        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee Salary")
        print("4. Delete Employee")
        print("5. Generate Payslip")
        print("6. View Payroll Records")
        print("7. Sort Employees by Salary")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            update_employee()

        elif choice == "4":
            delete_employee()

        elif choice == "5":
            generate_payslip()

        elif choice == "6":
            view_payroll()

        elif choice == "7":
            sort_employees()

        elif choice == "8":
            print("Thank you for using Employee Payroll System!")
            break

        else:
            print("Invalid choice. Please try again.")


# Start the program
if __name__ == "__main__":
    main()
