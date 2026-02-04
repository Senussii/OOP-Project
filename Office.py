from Employee import Employee

class Office:
    employeesNum = 0
    
    @classmethod
    def change_emps_num(cls, num):
        cls.employeesNum = num
        print(f"Total employees across all offices set to {num}")
    
    def __init__(self, name):
        self.name = name
        self.employees = []

    def get_all_employees(self):
        return self.employees
    
    def get_employee(self, empId):
        for employee in self.employees:
            if employee.id == empId:
                return employee
        return None
    
    def hire(self, employee):
        if employee not in self.employees:
            self.employees.append(employee)
            Office.employeesNum += 1
            print(f"{employee.name} has been hired at {self.name}!")
        else:
            print(f"{employee.name} is already an employee at {self.name}")
    
    def fire(self, empId):
        employee = self.get_employee(empId)
        if employee:
            self.employees.remove(employee)
            Office.employeesNum -= 1
            print(f"{employee.name} (ID: {empId}) has been fired from {self.name}")
        else:
            print(f"Employee with ID {empId} not found in {self.name}")
    
    def deduct(self, empId, deduction):
        employee = self.get_employee(empId)
        if employee:
            employee.salary -= deduction
            print(f"Deducted {deduction} L.E from {employee.name}'s salary. New salary: {employee.salary} L.E")
        else:
            print(f"Employee with ID {empId} not found")
    
    def reward(self, empId, reward):
        employee = self.get_employee(empId)
        if employee:
            employee.salary += reward
            print(f"Rewarded {employee.name} with {reward} L.E. New salary: {employee.salary} L.E")
        else:
            print(f"Employee with ID {empId} not found")
    
    def check_lateness(self, empId, moveHour):
        employee = self.get_employee(empId)
        if employee:
            target_hour = 9.0  # Work starts at 9:00 AM
            distance = employee.distanceToWork
            velocity = employee.car.velocity if employee.car.velocity > 0 else 60
            is_late = Office.calculate_lateness(target_hour, moveHour, distance, velocity)
            
            if is_late:
                self.deduct(empId, 10)
                print(f"{employee.name} is LATE!")
            else:
                self.reward(empId, 10)
                print(f"{employee.name} arrived ON TIME!")
        else:
            print(f"Employee with ID {empId} not found")
    
    @staticmethod
    def calculate_lateness(targetHour, moveHour, distance, velocity):
        """Calculate if employee will be late based on move hour, distance and velocity"""
        travel_time = distance / velocity 
        arrival_hour = moveHour + travel_time
        return arrival_hour > targetHour  