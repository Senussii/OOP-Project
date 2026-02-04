class Car:
    def __init__(self, name, fuelRate, velocity):
        self.name = name
        self._fuelRate = None
        self._velocity = None
        self.fuelRate = fuelRate  # Use property setter
        self.velocity = velocity  # Use property setter

    @property
    def fuelRate(self):
        return self._fuelRate
    
    @fuelRate.setter
    def fuelRate(self, value):
        if 0 <= value <= 100:
            self._fuelRate = value
        else:
            raise ValueError("Fuel rate must be between 0 and 100")
    
    @property
    def velocity(self):
        return self._velocity
    
    @velocity.setter
    def velocity(self, value):
        if 0 <= value <= 200:
            self._velocity = value
        else:
            raise ValueError("Velocity must be between 0 and 200")

    def run(self, velocity, distance):
        """Run the car: decreases fuel rate and changes velocity"""
        self.velocity = velocity
        distance_traveled = 0
        
        while distance > 0 and self.fuelRate > 0:
            # Calculate how far we can go with current fuel
            if distance >= 10:
                # Travel 10 km
                distance_traveled += 10
                distance -= 10
                self.fuelRate -= 10
                
                if self.fuelRate < 0:
                    self.fuelRate = 0
            else:
                # Travel remaining distance (less than 10 km)
                fuel_needed = (distance / 10) * 10
                if self.fuelRate >= fuel_needed:
                    distance_traveled += distance
                    self.fuelRate -= fuel_needed
                    distance = 0
                else:
                    # Not enough fuel for remaining distance
                    distance_proportion = self.fuelRate / 10
                    distance_traveled += distance_proportion * 10
                    distance -= distance_proportion * 10
                    self.fuelRate = 0
                break
        
        # Stop the car
        self.stop(distance)
        return distance_traveled
    
    def stop(self, remaining_distance=0):
        """Stop the car and print notification"""
        self.velocity = 0
        if remaining_distance > 0:
            print(f"Car stopped! Out of fuel. Remaining distance: {remaining_distance:.2f} km")
        else:
            print(f"Car stopped! You have arrived at your destination.")