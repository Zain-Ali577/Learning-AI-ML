# import random

# # Generate a random number between 1 and 100
# secret_number = random.randint(1, 100)

# print("🎯 Welcome to the Guessing Game!")
# print("Guess the number between 1 and 100")

# while True:
#     # Take user input
#     guess = int(input("Enter your guess: "))

#     # Check the guess
#     if guess < secret_number:
#         print("Too low! Try again.")
#     elif guess > secret_number:
#         print("Too high! Try again.")
#     else:
#         print("🎉 Congratulations! You guessed it right.")
#         break

# num = int(input("Enter a number: "))

# # Check if number is greater than 10
# if num > 10:
#     print("The number is greater than 10")
# else:
#     print("The number is not greater than 10")

# # Prime_num= [2,3,5,7,11]
# # print("first five prime number:", Prime_num)

# class car:
#     def __init__(self, brand, model, year ):
#         self.brand=brand
#         self.model=model
#         self.year=year
#     def display_details(self):
#         print(f"car details: {self.year} {self.brand} {self.model}")

# my_car = car('honda','city',2006)
# my_car.display_details()

# numbers = [1, 2, 3, 4, 5]
# numbers.append(7)
# print("update list: ",numbers)

# numbers = [1, 2, 3, 4, 5]
# copy_list= numbers.copy()
# numbers.clear()
# print("clear (): ",numbers)

# numbers = [1, 2, 3, 4, 5]
# numbers.reverse()
# print("reverse():", numbers)

# numbers.sort()
# print("sort():", numbers)
numbers = [1, 2, 3,2, 4, 5]
numbers.pop(2) # remove element at index 2
print("pop(2):", numbers)
numbers.insert(2, 99)  # insert 99 at index 2
print("insert(2, 99):", numbers)
numbers.extend([8, 9])
print("extend([8, 9]):", numbers)
# 6. index()
print("index(4):", numbers.index(4))  # position of 4
print("count(2):", numbers.count(2))  # how many times 2 appears
