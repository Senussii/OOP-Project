# OOP Project - Programming Fundamentals Using Python

## Project Description
This project implements an Object-Oriented Programming lab based on the story:
"Samy is an Employee. He works in ITI and He has a car. He goes everyday except weekends to ITI Smart Village Office by his fiat 128 car"

## Project Structure
```
.
├── person.py       # Person class (base class)
├── employee.py     # Employee class (inherits from Person)
├── car.py          # Car class
├── office.py       # Office class
├── main.py         # Main program demonstrating the story
└── README.md       # This file
```

## Classes Overview

### 1. Person Class (`person.py`)
Base class representing a person with:
- **Attributes**: name, money, mood, health_rate
- **Methods**:
  - `sleep(hours)`: Updates mood based on sleep hours
    - 7 hours → happy
    - < 7 hours → tired
    - > 7 hours → lazy
  - `eat(meals)`: Updates health based on meals
    - 3 meals → 100% health
    - 2 meals → 75% health
    - 1 meal → 50% health
  - `buy(items)`: Decreases money (10 L.E per item)

### 2. Employee Class (`employee.py`)
Inherits from Person, representing an employee with:
- **Additional Attributes**: id, car, email, salary, distance_to_work
- **Methods**:
  - `work(hours)`: Updates mood based on work hours
    - 8 hours → happy
    - > 8 hours → tired
    - < 8 hours → lazy
  - `drive(distance, velocity)`: Drives to destination
  - `refuel(gas_amount)`: Refuels the car
  - `send_mail(to, subject, message)`: Sends an email

### 3. Car Class (`car.py`)
Represents a car with:
- **Attributes**: name, fuel_rate (0-100), velocity (0-200)
- **Properties**: fuel_rate and velocity with validation
- **Methods**:
  - `run(velocity, distance)`: Runs the car
    - Fuel rate decreases by 10% every 10km
    - Stops when fuel runs out
  - `stop(remaining_distance)`: Stops the car

### 4. Office Class (`office.py`)
Manages employees with:
- **Class Variable**: employees_num (tracks total employees across all offices)
- **Attributes**: name, employees (list)
- **Methods**:
  - `get_all_employees()`: Returns list of all employees
  - `get_employee(emp_id)`: Returns employee by ID
  - `hire(employee)`: Hires an employee
  - `fire(emp_id)`: Fires an employee
  - `deduct(emp_id, deduction)`: Deducts from salary
  - `reward(emp_id, reward)`: Adds to salary
  - `check_lateness(emp_id, move_hour)`: Checks if late and applies reward/deduction
  - `calculate_lateness(...)`: Static method to calculate lateness
  - `change_emps_num(num)`: Class method to modify total employee count

## Story Implementation

The main program (`main.py`) demonstrates:

1. **Setup**:
   - Creates ITI Smart Village office
   - Creates Fiat 128 car
   - Creates Samy as an employee
   - Hires Samy at ITI

2. **Morning Routine**:
   - Samy sleeps 7 hours
   - Eats 2 meals
   - Buys 2 items (coffee and newspaper)

3. **Going to Work**:
   - Samy leaves at 8:00 AM
   - Drives 20 km to ITI at 60 km/h
   - System checks if he's late (should arrive before 9:00 AM)

4. **At Work**:
   - Samy works 8 hours
   - Sends email to manager

5. **End of Day**:
   - Views all employees
   - Refuels car for tomorrow
   - Displays final status

6. **Bonus Task**:
   - Opens a random website from a list

## How to Run

1. Make sure all files are in the same directory
2. Run the main program:
   ```bash
   python main.py
   ```
   or
   ```bash
   python3 main.py
   ```

## Requirements
- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Example Output

The program will display:
- Office creation and employee hiring
- Samy's morning routine (sleep, eat, buy)
- Driving to work with fuel consumption
- Lateness check (reward or deduction)
- Work activities and email sending
- Final status of Samy, his car, and the office
- Bonus: Random website opener

## Additional Features

The program also demonstrates:
- Different sleep, eat, and work hour scenarios
- Adding multiple employees
- Office management operations (hire, fire, reward, deduct)
- Lateness calculation for different scenarios
- Fuel consumption simulation
- Property validation (fuel_rate: 0-100, velocity: 0-200)

## Notes

- Distance from Samy's home to ITI: 20 km
- Work starts at: 9:00 AM
- Fuel decreases by 10% every 10km
- Late employees get -10 L.E deduction
- On-time employees get +10 L.E reward
