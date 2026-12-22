
import csv
import os
from datetime import datetime


# Function using *args
def calculate_total(*amounts):
    return sum(amounts)


# Closure: captures the tax rate
def make_tax_calculator(rate):
    return lambda gross_salary: gross_salary * rate


# Demonstrating default argument capture inside loops
def make_tax_calculators(rates):
    calculators = {}

    for rate in rates:
        calculators[rate] = lambda amount, r=rate: amount * r

    return calculators


# Save salary details into CSV
def save_payroll_record(employee, salary, month):

    file_exists = os.path.exists("payroll.csv")

    fieldnames = [
        "Employee ID",
        "Name",
        "Department",
        "Designation",
        "Month",
        "Basic Salary",
        "HRA",
        "Other Allowance",
        "Gross Salary",
        "Tax",
        "Other Deduction",
        "Net Salary"
    ]

    with open("payroll.csv", "a", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists or os.path.getsize("payroll.csv") == 0:
            writer.writeheader()

        writer.writerow({
            "Employee ID": employee.employee_id,
            "Name": employee.name,
            "Department": employee.department,
            "Designation": employee.designation,
            "Month": month,
            "Basic Salary": salary["basic_salary"],
            "HRA": salary["hra"],
            "Other Allowance": salary["other_allowance"],
            "Gross Salary": salary["gross_salary"],
            "Tax": salary["tax"],
            "Other Deduction": salary["other_deduction"],
            "Net Salary": salary["net_salary"]
        })



# Read payroll records from CSV
def read_payroll_records():

    with open("payroll.csv", "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


# Print payslip
def print_payslip(employee, salary, month):

    print("\n========== EMPLOYEE PAYSLIP ==========")
    print("Employee ID:", employee.employee_id)
    print("Name:", employee.name)
    print("Department:", employee.department)
    print("Designation:", employee.designation)
    print("Month:", month)

    print("--------------------------------------")
    print("Basic Salary: Rs.", round(salary["basic_salary"], 2))
    print("HRA: Rs.", round(salary["hra"], 2))
    print("Other Allowance: Rs.", round(salary["other_allowance"], 2))
    print("Gross Salary: Rs.", round(salary["gross_salary"], 2))
    print("Tax: Rs.", round(salary["tax"], 2))
    print("Other Deduction: Rs.", round(salary["other_deduction"], 2))

    print("--------------------------------------")
    print("NET SALARY: Rs.", round(salary["net_salary"], 2))
    print("======================================")


# Save activities into TXT file
def log_activity(message):

    with open("payroll_log.txt", "a", encoding="utf-8") as file:

        print(
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "-",
            message,
            file=file
        )
