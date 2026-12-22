# Name: Aditya Kumar
# ERP: RU-25-10096
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<8} {self.name:<18} {self.department:<15} Rs.{self.calculate_salary():>10,.2f}"

class FullTimeEmployee(Employee):
    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary * (1 + self.hra / 100 + self.da / 100) + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, *args, hourly_rate, hours_worked):
        super().__init__(*args)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, *args, stipend, attendance_factor):
        super().__init__(*args)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Aarav Sharma", "Engineering", 40000, hra=20, da=10, bonus=5000),
    PartTimeEmployee("E102", "Diya Patel", "Design", 0, hourly_rate=350, hours_worked=80),
    Intern("E103", "Kabir Verma", "Research", 0, stipend=12000, attendance_factor=0.9),
    FullTimeEmployee("E104", "Meera Joshi", "Finance", 35000, hra=18, da=8, bonus=3000),
]

def add_employee():
    kind = input("Type (full/part/intern): ").lower()
    emp_id = input("Employee ID: ")
    name = input("Name: ")
    dept = input("Department: ")
    if kind == "full":
        base = float(input("Base salary: "))
        employees.append(FullTimeEmployee(emp_id, name, dept, base,
            hra=float(input("HRA %: ")), da=float(input("DA %: ")), bonus=float(input("Bonus: "))))
    elif kind == "part":
        employees.append(PartTimeEmployee(emp_id, name, dept, 0,
            hourly_rate=float(input("Hourly rate: ")), hours_worked=float(input("Hours worked: "))))
    elif kind == "intern":
        employees.append(Intern(emp_id, name, dept, 0,
            stipend=float(input("Fixed stipend: ")), attendance_factor=float(input("Attendance factor (0-1): "))))
    else:
        print("Unknown employee type; no employee added.")

while True:
    print("\n1.View payroll 2.Add employee 0.Exit")
    choice = input("Choose: ").strip()
    if choice == "0":
        break
    if choice == "2":
        try: add_employee()
        except ValueError: print("Please enter valid numeric values.")
    elif choice == "1":
        print("\nID       Name               Department      Monthly salary")
        print("-" * 65)
        for employee in employees:
            print(employee.display_info())
        print("-" * 65)
        print(f"Total monthly expenditure: Rs.{sum(e.calculate_salary() for e in employees):,.2f}")
    else:
        print("Invalid choice.")
