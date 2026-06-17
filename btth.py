from abc import ABC,abstractmethod
from tabulate import tabulate
class Employee(ABC):
    def __init__(self,Employee_id , Employee_name , base_salary):
        self.Employee_id = Employee_id
        self.Employee_name = Employee_name
        self.base_salary = base_salary
    def display_info(self):
        print(
            f"Mã NV: {self.Employee_id} | "
            f"Họ tên: {self.Employee_name} | "
            f"Loại: {self.get_type()}"
        )
    def calculate_salary(self):
        pass

class FullTimeEmployee(Employee): 
    def __init__(self, Employee_id, Employee_name, base_salary,bonus):
        super().__init__(Employee_id, Employee_name, base_salary)
        self.bonus = bonus
    def calculate_salary(self): 
        return self.base_salary + self.bonus
    def get_type(self):
        return "Full-Time"
    
class PartTimeEmployee(Employee): 
    def __init__(self, Employee_id, Employee_name, base_salary,working_hours,hourly_rate):
        super().__init__(Employee_id, Employee_name, base_salary)
        self.working_hours = working_hours
        self.hourly_rate  = hourly_rate

    def calculate_salary(self): 
        return self.working_hours * self.hourly_rate
    def get_type(self):
        return "Part-Time"
    
class InternEmployee(Employee): 
    def __init__(self, Employee_id, Employee_name, base_salary, allowance):
        super().__init__(Employee_id, Employee_name, base_salary)
        self.allowance = allowance
    def calculate_salary(self): 
        return self.allowance
    def get_type(self):
        return "Intern"

employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 80, 50000,5),
    InternEmployee("E003", "Le Van C", 3000000,200)
]
def display_employees(employees):
    print("\n--- DANH SÁCH NHÂN VIÊN ---")

    for employee in employees:
        employee.display_info()
def display_salaries(employees):
    print("\n--- BẢNG LƯƠNG NHÂN VIÊN ---")

    for employee in employees:
        salary = employee.calculate_salary()
        print(
            f"{employee.Employee_id} | "
            f"{employee.Employee_name} | "
            f"Lương: {salary:,} VND"
        )

def display_menu(): 
    print("""
=== EMPLOYEE SALARY MANAGER ===
1. Xem danh sách nhân viên
2. Tính lương toàn bộ nhân viên
3. Thoát chương trình
================================

""")

def main(): 
    display_menu()
    choice = int(input("Chọn chức năng (1-3):"))

    match choice: 
        case 1:
            display_employees(employees)
        case 2:
            display_salaries(employees)
        case 3: 
            print("Thoát chương trình!!!")
            return
main()