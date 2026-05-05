# def sum (a,b) :
#     return a + b 

# num1= int (input("Enter a number: "))
# num2= int (input("Enter a number :"))
# result= sum(num1,num2)
# print("The product is:" ,result)

# Function to check prime number
# def is_prime(num):
#     if num < 2:  # Prime numbers start from 2
#         return False
#     for i in range(2, int(num ** 0.5) + 1):  # Check divisors up to sqrt(num)
#         if num % i == 0:
#             return False
#     return True

# # Example usage
# n = int(input("Enter a number: "))
# if is_prime(n):
#     print(n, "is a Prime number")
# else:
#     print(n, "is Not a Prime number")


# # abu_bakar= ("abu bakar is a nice boy")
# # print(abu_bakar)


# class student:
#     def __init__(self, name,rollnum):
#         self.name = name
#         self.rollnum = rollnum

#     def __str__(self):
#         f"MY NAME IS : {self.name} and my rollnum is {self.rollnum}"    
#         return

# class Lab:
#     def __init__(self, name):
#         self.name = name

# class ChildClass(Lab):
#     def __init__(self, name, age):
#         super().__init__(name)
#         self.age = age

#     def show_details(self):
#         print(f"My Name is: {self.name}, and Age is : {self.age}")

# p1= ChildClass("Zain", 24)
# p1.show_details()        

# class Zain:
#   def __init__(self, name) -> None:
#       self.name = name
      
# class Ali (Zain):  
#   def __init__(self,name,age ) -> None:
#       super().__init__(name)
#       self.age= age
#   def show_details(self):
#    print(f"My zain is :{self.name}, and age is :{self.age}")

# object_p1= Ali("hamza",21)
# object_p1.show_details()
import numpy as np
arr= np.array([1,2,3])
print(arr)