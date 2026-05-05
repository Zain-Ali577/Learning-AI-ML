import math
import random
from datetime import date, datetime

# 1. Lambda to calculate square of a number
square = lambda x: x ** 2


# 2. map() + lambda → Celsius to Fahrenheit
celsius = [0, 20, 37, 100]
fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))


# 3. filter() + lambda → Even numbers
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_nums = list(filter(lambda x: x % 2 == 0, nums))


# 4. map() + lambda → Capitalize first letter
words = ['apple', 'banana', 'cherry']
capitalized = list(map(lambda w: w.capitalize(), words))


# 5. filter() + lambda → Numbers greater than 50
numbers = [10, 55, 67, 32, 90, 45]
greater_than_50 = list(filter(lambda x: x > 50, numbers))


# 6. map() + lambda → Cube of numbers
cubes = list(map(lambda x: x ** 3, [1, 2, 3, 4, 5]))


# 7. filter() + lambda → Palindromes
strings = ['madam', 'apple', 'level', 'world', 'noon']
palindromes = list(filter(lambda s: s == s[::-1], strings))


# 8. map() + lambda → Positive, negative, or zero
nums2 = [-5, 0, 7, -2, 10]
signs = list(map(lambda x: 'Positive' if x > 0 else ('Negative' if x < 0 else 'Zero'), nums2))


# 9. filter() + lambda → Prime numbers
is_prime = lambda n: n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1))
prime_numbers = list(filter(is_prime, [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]))


# 10. map() + lambda → Length of each word
sentence = "Python is powerful and simple"
word_lengths = list(map(lambda w: len(w), sentence.split()))


# 11. Factorial of each number in a list
numbers_fact = [3, 5, 7]
factorials = list(map(math.factorial, numbers_fact))


# 12. Generate 6-digit OTP
otp = random.randint(100000, 999999)


# 13. Days left until next birthday
def days_until_birthday(birth_month, birth_day):
    today = date.today()
    current_year = today.year
    birthday = date(current_year, birth_month, birth_day)
    if birthday < today:
        birthday = date(current_year + 1, birth_month, birth_day)
    return (birthday - today).days


# Example: birthday on 25th December
days_left = days_until_birthday(12, 25)
