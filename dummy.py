class Car:
    number_of_wheels = 4
    def __init__(self,make,model,year,color,mileage = 0):
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.mileage = mileage
        self.is_engine_on = False
    def start_engine(self):
        if not self.is_engine_on:
            print(f"The {self.color} {self.make} {self.model}'s engine is starting.")
            self.is_engine_on = True
        else:
            print(f"The {self.color} {self.make} {self.model}'s engine is already on.")
    def stop_engine(self):
        if self.is_engine_on:
            print(f"The {self.color} {self.make} {self.model}'s engine is stopping.")
            self.is_engine_on = False
        else:
            print(f"The {self.color} {self.make} {self.model}'s engine is already off.")

    def drive(self, distance):
        if self.is_engine_on:
            self.mileage += distance
            print(f"The {self.color} {self.make} {self.model} is driving {distance} miles.")
            print(f"Current Mileage: {self.mileage} miles.")
        else:
            print(f"Cannot drive! The {self.make} {self.model}'s engine is off. Please start the engine first.")

    def get_info(self):
        return (f"Make: {self.make}, Mode: {self.model}, Year: {self.year},"
               f"Color: {self.color}, Mileage: {self.mileage} miles, "
               f"Engine on: {self.is_engine_on}")

my_car = Car("BMW","I20",2020,"RED")
dad_car = Car("BENZ","TENSOR",2025,"WHITE",mileage = 132)
print(my_car.get_info())
print(dad_car.get_info())

'''
Make: BMW, Mode: I20, Year: 2020,Color: RED, Mileage: 0 miles, Engine on: False
Make: BENZ, Mode: TENSOR, Year: 2025,Color: WHITE, Mileage: 132 miles, Engine on: False
'''

print(dad_car.start_engine())
print(dad_car.get_info())
'''
Make: BENZ, Mode: TENSOR, Year: 2025,Color: WHITE, Mileage: 132 miles, Engine on: True
'''
print(dad_car.stop_engine())
'''
The WHITE BENZ TENSOR's engine is stopping.
None
'''