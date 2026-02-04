from Office import Office
from Employee import Employee
from Car import Car

def main():
    """Main function demonstrating the story"""
    
    print("\n" + "="*60)
    print("STORY: Samy's Day at ITI")
    print("="*60)
    
    # Create ITI Office
    print("\n--- Setting up ITI Office ---")
    iti = Office("ITI Smart Village")
    print(iti)
    
    # Create Samy's car (Fiat 128)
    print("\n--- Creating Samy's Car ---")
    fiat_128 = Car(name="Fiat 128", fuelRate=100, velocity=0)
    print(fiat_128)
    
    # Create Samy as an Employee
    print("\n--- Creating Samy (Employee) ---")
    samy = Employee(
        name="Samy",
        id="ITI001",
        car=fiat_128,
        salary=5000,
        distanceToWork=20,  # 20 km from home to ITI
        money=2000,
        email="samy@iti.gov.eg"
    )
    print(samy)
    
    # Hire Samy at ITI
    print("\n--- Hiring Samy at ITI ---")
    iti.hire(samy)
    print(iti)
    
    # Morning Routine
    print("\n" + "="*60)
    print("MORNING ROUTINE")
    print("="*60)
    
    # Samy sleeps
    print("\n--- Samy's Sleep ---")
    samy.sleep(7)  # 7 hours - should be happy
    
    # Samy eats breakfast
    print("\n--- Samy's Breakfast ---")
    samy.eat(2)  # 2 meals - 75% health
    
    # Samy buys coffee before leaving
    print("\n--- Samy Buys Coffee ---")
    samy.buy(2)  # Buy 2 items (coffee and newspaper)
    
    # Going to Work
    print("\n" + "="*60)
    print("GOING TO WORK")
    print("="*60)
    
    # Samy leaves home at 8:00 AM
    move_hour = 8.0
    print(f"\n--- Samy leaves home at {move_hour}:00 AM ---")
    
    # Check initial fuel
    print(f"Initial fuel: {samy.car.fuelRate}%")
    
    # Drive to work (20 km)
    distance_traveled = samy.drive(distance=20, velocity=60)
    
    # Check fuel after driving (should decrease by 10% per 10km)
    print(f"\nFuel after driving {distance_traveled:.2f} km: {samy.car.fuelRate}%")
    
    # Check if Samy is late
    print("\n--- Checking Lateness ---")
    iti.check_lateness(empId="ITI001", moveHour=move_hour)
    
    # At Work
    print("\n" + "="*60)
    print("AT WORK")
    print("="*60)
    
    # Samy works
    print("\n--- Samy's Work ---")
    samy.work(8)  # 8 hours - should be happy
    
    # Samy sends an email
    print("\n--- Samy Sends Email ---")
    samy.send_mail(
        to="manager@iti.gov.eg",
        subject="Daily Report",
        message="Today's tasks completed successfully!"
    )
    
    # End of Day
    print("\n" + "="*60)
    print("END OF DAY")
    print("="*60)
    
    # Get all employees in ITI
    print("\n--- All ITI Employees ---")
    all_employees = iti.get_all_employees()
    for emp in all_employees:
        print(f"  - {emp.name} (ID: {emp.id})")
    
    # Refuel car for tomorrow
    print("\n--- Refueling Car for Tomorrow ---")
    samy.refuel(100)
    
    # Final status
    print("\n" + "="*60)
    print("FINAL STATUS")
    print("="*60)
    print(f"\n{samy}")
    print(f"\n{samy.car}")
    print(f"\n{iti}")
    
    # Additional Demonstrations
    print("\n" + "="*60)
    print("ADDITIONAL DEMONSTRATIONS")
    print("="*60)
    
    # Test different scenarios
    print("\n--- Testing Different Sleep Hours ---")
    samy.sleep(6)  # Should be tired
    samy.sleep(9)  # Should be lazy
    
    print("\n--- Testing Different Meal Counts ---")
    samy.eat(1)  # 50% health
    samy.eat(3)  # 100% health
    
    print("\n--- Testing Different Work Hours ---")
    samy.work(6)  # Should be lazy
    samy.work(10)  # Should be tired
    
    # Create another employee to demonstrate office methods
    print("\n--- Adding Another Employee ---")
    honda_civic = Car(name="Honda Civic", fuelRate=80, velocity=0)
    ahmed = Employee(
        name="Ahmed",
        id="ITI002",
        car=honda_civic,
        salary=6000,
        distanceToWork=15,
        email="ahmed@iti.gov.eg"
    )
    iti.hire(ahmed)
    
    print("\n--- Testing Office Methods ---")
    print(f"Get employee ITI002: {iti.get_employee('ITI002').name}")
    print(f"Total employees: {len(iti.get_all_employees())}")
    
    print("\n--- Testing Lateness Calculation ---")
    # Ahmed leaves at 8:30, 15km distance, 60 km/h
    # Travel time = 15/60 = 0.25 hours = 15 minutes
    # Arrival = 8:30 + 0:15 = 8:45 (ON TIME)
    iti.check_lateness("ITI002", moveHour=8.5)
    
    # Fire an employee
    print("\n--- Testing Fire Method ---")
    iti.fire("ITI002")
    print(f"Employees after firing: {len(iti.get_all_employees())}")
    

if __name__ == "__main__":
    main()