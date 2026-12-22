
from payroll import calculate_total, make_tax_calculator


# Base class
class Employee:

    def __init__(self, employee_id, name, department,
                 designation, basic_salary):

        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.designation = designation
        self.basic_salary = float(basic_salary)

    # Common salary calculation
    def _calculate(self, allowance_rate):

        hra = self.basic_salary * 0.20

        other_allowance = self.basic_salary * allowance_rate

        gross_salary = calculate_total(
            self.basic_salary,
            hra,
            other_allowance
        )

        tax_calculator = make_tax_calculator(0.05)

        tax = tax_calculator(gross_salary)

        other_deduction = self.basic_salary * 0.02

        net_salary = gross_salary - calculate_total(
            tax,
            other_deduction
        )

        return {
            "basic_salary": self.basic_salary,
            "hra": hra,
            "other_allowance": other_allowance,
            "gross_salary": gross_salary,
            "tax": tax,
            "other_deduction": other_deduction,
            "net_salary": net_salary
        }

    def calculate_salary(self):

        return self._calculate(0.10)

    def to_dict(self):

        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "department": self.department,
            "designation": self.designation,
            "basic_salary": self.basic_salary
        }


# Inheritance
class Manager(Employee):

    def calculate_salary(self):

        return self._calculate(0.15)


class Developer(Employee):

    def calculate_salary(self):

        return self._calculate(0.12)


# Create employee object from dictionary data
def create_employee(data):

    designation = data["designation"].lower()

    if designation == "manager":
        employee_class = Manager

    elif designation == "developer":
        employee_class = Developer

    else:
        employee_class = Employee

    return employee_class(**data)
