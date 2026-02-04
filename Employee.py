from Person import Person
from Car import Car

class Employee(Person):
    def __init__(self, name, id, car, salary, distanceToWork, money=0, mood="neutral", healthRate="0%", email=""):
        super().__init__(name, money, mood, healthRate)
        self.id = id
        self.car = car
        self.email = email
        self.salary = salary
        self.distanceToWork = distanceToWork
    
    def work(self, hours):
        if hours == 8:
            self.mood = "Happy"
            print(f"This Employee is {self.mood}")
        elif hours > 8:
            self.mood = "Tired"
            print(f"This Employee is {self.mood}")
        else:
            self.mood = "Lazy"
            print(f"This Employee is {self.mood}")  
             
    def drive(self, distance, velocity):
        """Drive to destination - gives order to car's run method"""
        print(f"{self.name} is driving {self.car.name} to work ({distance} km)")
        return self.car.run(velocity, distance)
    
    def refuel(self, gasAmount=100):
        """Refuel the car"""
        new_fuel = self.car.fuelRate + gasAmount
        if new_fuel > 100:
            self.car.fuelRate = 100
        else:
            self.car.fuelRate = new_fuel
        print(f"Refueled! Current fuel: {self.car.fuelRate}%")
    
    def send_mail(self, to="", subject="", message=""):
        """Send an email"""
        print(f"\n📧 Email Sent!")
        print(f"From: {self.email}")
        print(f"To: {to}")
        print(f"Subject: {subject}")
        print(f"Message: {message}")