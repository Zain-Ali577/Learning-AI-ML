# Q#1
# class car:
#     def __init__(self, brand, model):
#         self.brand =brand
#         self.model =model
# my_car=car("toyota", "carola")

# print(f"my car brand: {my_car.brand} and his model is {my_car.model}")        

# Q#2

# class student:
#     def __init__(self,name):
#         self.name = name
#     def greet(self):
#         print("Hello,my name is ", self.name)     
# student1=student("zain ")
# student1.greet()

# Q#3

# class book:
#     def __init__(self, title,author):
#         self.title = title
#         self.author = author
# book1= book("python basics", "Taib ali ")
# print(f"book name is {book1.title} and his writer is {book1.author}")       
# 

# Q#4

# Define the Rectangle class
class Rectangle:
    def __init__(self, length, width):  # constructor
        self.length = length
        self.width = width

    # Method to calculate area
    def area(self):
        return self.length * self.width

    # Method to calculate perimeter
    def perimeter(self):
        return 2 * (self.length + self.width)

# Example usage
rect1 = Rectangle(10, 5)   # create an object

print("Area:", rect1.area())
print("Perimeter:", rect1.perimeter()) 


# # Q#5

# # Define the Employee class
# class Employee:
#     def __init__(self, name, salary):   # constructor
#         self.name = name
#         self.salary = salary

#     # Method to update salary
#     def update_salary(self, new_salary):
#         self.salary = new_salary

# # Example usage
# emp1 = Employee("Ali", 50000)  # Step 1: create object

# print("Original Salary:", emp1.salary)  # Step 2: print original salary

# emp1.update_salary(60000)  # Step 3: update salary

# print("Updated Salary:", emp1.salary)  # Step 4: print updated salary


# Q#6

# Define the Account class
class Account:
    def __init__(self, owner, balance=0):   # balance has a default value of 0
        self.owner = owner
        self.balance = balance

    # Method to display account details
    def display(self):
        print(f"Owner: {self.owner}, Balance: {self.balance}")

# Create two accounts
acc1 = Account("Ali")             # Default balance (0)
acc2 = Account("Sara", 5000)      # Custom balance

# Display account details
acc1.display()
acc2.display()
