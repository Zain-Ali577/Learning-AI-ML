# def is_prime(num):
#     if num < 2:  # Prime numbers start from 2
#         return False
    
#     for i in range(2, int(num ** 0.5) + 1):  # Only check up to sqrt(num)
#         if num % i == 0:  # If divisible, not prime
#             return False
#     return True  # No divisors found → Prime


# # Example usage
# n = int(input("Enter a number: "))
# if is_prime(n):
#     print(n, "is a Prime number")
# else:
#     print(n, "is Not a Prime number")

# 2. Reverse a string without slicing
def reverse_string(s):
    rev = ''
    for ch in s:
        rev = ch + rev
    return rev


# 3. Fibonacci sequence up to n terms
def fibonacci(n):
    seq = [0, 1]
    for i in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq[:n]


# 4. Check if two strings are anagrams
def are_anagrams(s1, s2):
    return sorted(s1.replace(" ", "").lower()) == sorted(s2.replace(" ", "").lower())


# 5. Find max number in list without using max()
def find_max(lst):
    largest = lst[0]
    for num in lst:
        if num > largest:
            largest = num
    return largest


# 6. Count frequency of elements in a list
def frequency_count(lst):
    freq = {}
    for item in lst:
        freq[item] = freq.get(item, 0) + 1
    return freq


# 7. Factorial of a number
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact


# 8. Check palindrome string
def is_palindrome(s):
    return s == s[::-1]


# 9. Find second largest number in list
def second_largest(lst):
    lst = list(set(lst))  # remove duplicates
    lst.sort()
    return lst[-2]


# 10. GCD (Greatest Common Divisor)
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# 11. Armstrong number check
def is_armstrong(num):
    digits = str(num)
    power = len(digits)
    return num == sum(int(d) ** power for d in digits)


# 12. Sum of digits of a number
def sum_of_digits(num):
    total = 0
    while num > 0:
        total += num % 10
        num //= 10
    return total


# 13. Transpose of a matrix
def transpose(matrix):
    return [[matrix[j][i] for j in range(len(matrix))] for i in range(len(matrix[0]))]


# 14. Unique elements in a list
def unique_elements(lst):
    return list(set(lst))


# 15. Pascal’s Triangle up to n rows
def pascal_triangle(n):
    triangle = [[1]]
    for i in range(1, n):
        prev = triangle[-1]
        row = [1]
        for j in range(1, len(prev)):
            row.append(prev[j - 1] + prev[j])
        row.append(1)
        triangle.append(row)
    return triangle


# 16. Count vowels in a string
def count_vowels(s):
    vowels = 'aeiouAEIOU'
    return sum(1 for ch in s if ch in vowels)


# 17. Binary search on sorted list
def binary_search(lst, target):
    low, high = 0, len(lst) - 1
    while low <= high:
        mid = (low + high) // 2
        if lst[mid] == target:
            return mid
        elif lst[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# 18. Find longest word in a sentence
def longest_word(sentence):
    words = sentence.split()
    return max(words, key=len)


# 19. Check if number is even or odd
def even_or_odd(num):
    return "Even" if num % 2 == 0 else "Odd"


# 20. Find missing number in natural numbers list
def find_missing_number(lst):
    n = len(lst) + 1
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(lst)

