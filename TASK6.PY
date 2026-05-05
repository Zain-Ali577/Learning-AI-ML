# num = int(input("Enter a number: "))

# # # Check even or odd
# # if num % 2 == 0:
# #     print(num, "is Even")
# # else:
# #     print(num, "is Odd")

# # Q2
# num = float(input("Enter a number:"))
# if num>0 :
#        print(num,"is positive")
# elif num <0:
#      print(num, "is Negative")
# else :
#      print ("The number is zero")     

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# # Nested if logic
# if a >= b:
#     if a >= c:
#         print("The largest number is:", a)
#     else:
#         print("The largest number is:", c)
# else:
#     if b >= c:
#         print("The largest number is:", b)
#     else:
#         print("The largest number is:", c)


# Take input from user
# year = int(input("Enter a year: "))

# # Check leap year condition
# if (year % 4 == 0) and (year % 100 != 0 or year % 400 == 0):
#     print(year, "is a Leap Year")
# else:
#     print(year, "is Not a Leap Year")

# Take marks input
# marks = int(input("Enter student marks: "))

# # Grading system
# if marks > 95:
#     print("Grade: A+")
# elif marks >= 90:
#     print("Grade: A")
# elif marks >= 80:
#     print("Grade: B")
# elif marks >= 70:
#     print("Grade: C")
# elif marks >= 60:
#     print("Grade: D")
# else:
#     print("Grade: F (Fail)")    

# # Take input from user
# ch = input("Enter a single character: ").lower()

# # Check vowel or consonant
# if ch in ['a', 'e', 'i', 'o', 'u']:
#     print("Vowel")
# else:
#     print("Consonant")



# # Take input from user
# num = int(input("Enter a number: "))

# # Check divisibility
# if num % 3 == 0 and num % 5 == 0:
#     print("Divisible")
# else:
#     print("Not Divisible")    

# # 8. Print all even numbers from 1 to 50
# print("Even numbers from 1 to 50:")
# for i in range(1, 51):
#     if i % 2 == 0:
#         print(i, end=" ")
# print("\n")

# # 9. Factorial of a given number
# num = int(input("Enter a number for factorial: "))
# fact = 1
# for i in range(1, num + 1):
#     fact *= i
# print("Factorial of", num, "is:", fact)

# # 10. Sum of numbers from 1 to N
# N = int(input("Enter N for sum: "))
# total = 0
# for i in range(1, N + 1):
#     total += i
# print("Sum from 1 to", N, "is:", total)

# # 11. Multiplication table
# n = int(input("Enter a number for multiplication table: "))
# for i in range(1, 11):
#     print(n, "x", i, "=", n * i)

# # 12. Reverse of a string
# text = input("Enter a string to reverse: ")
# print("Reversed string:", text[::-1])

# # 13. Check if a number is prime
# prime_num = int(input("Enter a number to check prime: "))
# is_prime = True
# if prime_num < 2:
#     is_prime = False
# else:
#     for i in range(2, int(prime_num ** 0.5) + 1):
#         if prime_num % i == 0:
#             is_prime = False
#             break
# print("Prime" if is_prime else "Not Prime")


# # ---------------- WHILE LOOP TASKS ----------------

# # 14. Print numbers from 10 to 1
# print("Numbers from 10 to 1:")
# i = 10
# while i >= 1:
#     print(i, end=" ")
#     i -= 1
# print("\n")

# # 15. Sum of digits of a number
# num = int(input("Enter a number for digit sum: "))
# sum_digits = 0
# temp = num
# while temp > 0:
#     sum_digits += temp % 10
#     temp //= 10
# print("Sum of digits:", sum_digits)

# # 16. Reverse a number
# num = int(input("Enter a number to reverse: "))
# rev = 0
# temp = num
# while temp > 0:
#     rev = rev * 10 + temp % 10
#     temp //= 10
# print("Reversed number:", rev)

# # 17. Keep input until 0, then sum
# print("Enter numbers (0 to stop):")
# sum_all = 0
# while True:
#     n = int(input())
#     if n == 0:
#         break
#     sum_all += n
# print("Total sum is:", sum_all)

# # 18. Smallest divisor of a number greater than 1
# num = int(input("Enter a number to find smallest divisor: "))
# divisor = 2
# while divisor <= num:
#     if num % divisor == 0:
#         print("Smallest divisor is:", divisor)
#         break
#     divisor += 1


# # ---------------- MIXED TASKS ----------------

# # 19. Count digits in a number
# num = int(input("Enter a number to count digits: "))
# count = 0
# temp = num
# while temp > 0:
#     temp //= 10
#     count += 1
# print("Number of digits:", count)

# # 20. Check palindrome
# num = int(input("Enter a number to check palindrome: "))
# temp = num
# rev = 0
# while temp > 0:
#     rev = rev * 10 + temp % 10
#     temp //= 10
# if num == rev:
#     print("Palindrome")
# else:
#     print("Not Palindrome")    