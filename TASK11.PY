# class Empolyee:
#         def __init__(self,name,salary):
                
#             self.name = name
#             self.salary = salary

# class manager(Empolyee):
#       def __init__(self, name, salary, bonus):
#             super().__init__(name, salary)
#             self.bonus = bonus

#       def total_salary(self, thresold):
#             if self.salary>thresold:
#                   return self.salary +self.bonus
#             else:
#                   return "not eligble for bonus " 
# P1 = manager("zain",6000,1000)
# P2 = manager("Ali", 7000, 3000)             

# print(f"{P1.name}:{P1.total_salary(5600)}")
# print(f"{P2.name}:{P2.total_salary(7899)}")


# # Q#3
# # parent class 1
# class Teacher :
#     def tech (self):
#         print ("Teaching students....")

# # parent class 2
# class Researcher :
#     def research (self):
#         print ("conducting research ...")

# # child class 1 
# class professor (Teacher, Researcher):
#     def evaluate_students(self):
#         print("Evaluating students...")

# # Create Professor object
# prof = Professor()

# # Call methods from both parents + child
# prof.teach()              # from Teacher
# prof.research()           # from Researcher
# prof.evaluate_students()  # from Professor

# # Check Method Resolution Order (MRO)
# print("\nMRO of Professor class:")
# print(Professor.mro())

# # q#4

# class Engine:
#     def __init__(self):
#         self.running = False  # Engine status

#     def start_engine(self, success=True):
#         """Try to start the engine."""
#         if success:
#             self.running = True
#             print("Engine started successfully.")
#         else:
#             self.running = False
#             print("Engine failed to start!")

# class Wheels:
#     def rotate_wheels(self):
#         print("Wheels are rotating...")

# class Car(Engine, Wheels):
#     def __init__(self):
#         super().__init__()  # Initialize Engine (running = False)

#     def drive(self):
#         if self.running:   # Check if engine is running before driving
#             self.rotate_wheels()
#             print("Car is driving...")
#         else:
#             print("Car cannot drive because the engine is not running.")

# # --- Simulation ---
# my_car = Car()

# # Case 1: Engine fails
# my_car.start_engine(success=False)
# my_car.drive()

# print("----")

# # Case 2: Engine starts successfully
# my_car.start_engine(success=True)
# my_car.drive()

# # Q#5
# class LivingBeing:
#     def info(self):
#         print("I am a living being.")

# class Animal(LivingBeing):
#     def info(self):
#         super().info()  # Call parent info()
#         print("I am an animal.")

# class Dog(Animal):
#     def info(self):
#         super().info()  # Call parent info()
#         print("I am a dog.")

# # --- Test ---
# d = Dog()
# d.info()

# # Q#6
# class Device:
#     def __init__(self, brand):
#         self.brand = brand

# class Computer(Device):
#     def __init__(self, brand, processor):
#         super().__init__(brand)
#         self.processor = processor

# class Laptop(Computer):
#     def __init__(self, brand, processor, ram):
#         super().__init__(brand, processor)
#         self.ram = ram

# # Function to print all attributes
# def show_laptop_details(laptop_obj):
#     print(f"Brand: {laptop_obj.brand}")
#     print(f"Processor: {laptop_obj.processor}")
#     print(f"RAM: {laptop_obj.ram}")

# # --- Test ---
# my_laptop = Laptop("Dell", "Intel i7", "16GB")
# show_laptop_details(my_laptop)

# # Q#7
# class Vehicle:
#     def __init__(self, speed):
#         self.speed = speed

# class Car(Vehicle):
#     def __init__(self, speed, fuel_efficiency):
#         super().__init__(speed)
#         self.fuel_efficiency = fuel_efficiency

# class Bike(Vehicle):
#     def __init__(self, speed, mileage):
#         super().__init__(speed)
#         self.mileage = mileage

# class Truck(Vehicle):
#     def __init__(self, speed, load_capacity):
#         super().__init__(speed)
#         self.load_capacity = load_capacity

# # Function to find fastest vehicle
# def find_fastest_vehicle(vehicles):
#     fastest = max(vehicles, key=lambda v: v.speed)  # compare by speed
    
#     if isinstance(fastest, Car):
#         print(f"Fastest Vehicle: Car | Speed: {fastest.speed} km/h | Efficiency: {fastest.fuel_efficiency} km/l")
#     elif isinstance(fastest, Bike):
#         print(f"Fastest Vehicle: Bike | Speed: {fastest.speed} km/h | Mileage: {fastest.mileage} km/l")
#     elif isinstance(fastest, Truck):
#         print(f"Fastest Vehicle: Truck | Speed: {fastest.speed} km/h | Load: {fastest.load_capacity} tons")

# # --- Test ---
# vehicles = [
#     Car(180, 15),
#     Bike(120, 40),
#     Truck(100, 20)
# ]

# find_fastest_vehicle(vehicles)


# Q#8
# class Person:
#     def __init__(self, name):
#         self.name = name

# class Student(Person):
#     def study(self):
#         print(f"{self.name} is studying.")

# class Teacher(Person):
#     def teach(self):
#         print(f"{self.name} is teaching.")

# class Doctor(Person):
#     def treat(self):
#         print(f"{self.name} is treating patients.")

# # --- Test with Polymorphism ---
# people = [
#     Student("Ali"),
#     Teacher("Sara"),
#     Doctor("Hamza")
# ]

# for person in people:
#     if isinstance(person, Student):
#         person.study()
#     elif isinstance(person, Teacher):
#         person.teach()
#     elif isinstance(person, Doctor):
#         person.treat()
