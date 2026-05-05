# class BankAccount:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         print(f"{amount} deposited. New balance: {self.balance}")

#     def withdraw(self, amount):
#         if self.balance >= amount:
#             self.balance -= amount
#             print(f"{amount} withdrawn. New balance: {self.balance}")
#         else:
#             print("Insufficient balance!")

# class SavingsAccount(BankAccount):
#     def withdraw(self, amount):
#         if self.balance - amount < 500:
#             print("Cannot withdraw — minimum balance of 500 required.")
#         else:
#             super().withdraw(amount)

# # Demonstration
# acc1 = BankAccount("Ali", 1000)
# acc1.withdraw(700)

# acc2 = SavingsAccount("Zain", 1200)
# acc2.withdraw(800)

# # Q#2Method Resolution Order (MRO)
# class A:
#     def show(self):
#         print("A")

# class B:
#     def show(self):
#         print("B")

# class C(A, B):
#     pass

# obj = C()
# obj.show()  # Output: A (because MRO = C -> A -> B)


# Q#3 Super Keyword Usage
# class Vehicle:
#     def info(self):
#         print("This is a vehicle")

# class Car(Vehicle):
#     def info(self):
#         super().info()
#         print("This is a car")

# Car().info()

# Q#4Polymorphism with Method Overriding
import math

class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def area(self, length, width):
        return length * width

class Circle(Shape):
    def area(self, radius):
        return math.pi * radius * radius

choice = input("Enter shape (circle/rectangle): ").lower()
if choice == "circle":
    r = float(input("Enter radius: "))
    print("Area:", Circle().area(r))
elif choice == "rectangle":
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    print("Area:", Rectangle().area(l, w))

# Q#5Hierarchical Inheritance
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# class Teacher(Person):
#     def teach(self):
#         print(f"{self.name} is teaching.")

# class Student(Person):
#     def study(self):
#         print(f"{self.name} is studying.")

# t = Teacher("Ali", 40)
# s = Student("Zain", 20)

# t.teach()
# s.study()


# Q6. Hybrid Inheritance with super()
# class Employee:
#     def __init__(self, name, emp_id):
#         self.name = name
#         self.emp_id = emp_id

# class Manager(Employee):
#     def __init__(self, name, emp_id):
#         super().__init__(name, emp_id)
#     def manage(self):
#         print(f"{self.name} is managing team.")

# class Developer(Employee):
#     def __init__(self, name, emp_id):
#         super().__init__(name, emp_id)
#     def develop(self):
#         print(f"{self.name} is developing software.")

# class TeamLead(Manager, Developer):
#     def __init__(self, name, emp_id):
#         super().__init__(name, emp_id)

# lead = TeamLead("Zain", 101)
# lead.manage()
# lead.develop()

# Q7. Encapsulation & Access Modifiers

# class Student:
#     def __init__(self):
#         self.__marks = 0

#     def set_marks(self, marks):
#         if 0 <= marks <= 100:
#             self.__marks = marks
#         else:
#             print("Invalid marks")

#     def get_marks(self):
#         return self.__marks

# s = Student()
# s.set_marks(95)
# print("Marks:", s.get_marks())

# Q9. Abstract Class & Overriding
# from abc import ABC, abstractmethod

# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass

# class Dog(Animal):
#     def sound(self):
#         return "Bark"

# class Cat(Animal):
#     def sound(self):
#         return "Meow"

# dog = Dog()
# cat = Cat()
# print(dog.sound(), "|", cat.sound())


# Q10. Multiple Inheritance Conflict
class Printer:
    def display(self):
        print("From Printer")

class Scanner:
    def display(self):
        print("From Scanner")

class AllInOne(Printer, Scanner):
    pass

obj = AllInOne()
obj.display()  # Output: From Printer (MRO chooses Printer first)
