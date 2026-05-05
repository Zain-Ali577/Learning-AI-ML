# Q1
# age_str=input("Enter a age:")
# age=int(age_str)
# print("your age is:", age)

# #Q2
# zain=input("enter the string:")
# reversed_zain= zain[::-1]
# print("reversed string:",reversed_zain)

# # Q#3
# s = "Hello World"
# substring=s[-5:]
# print(substring)

# Q2 :USE ALL THE BELOW METHODS OF STRING NAD PRINT OUTPOUT
s="hello world"
s2="Hello"
s3="12345"
s4="Hello123"
# print("orignal string:", s)
# # print("capitalize():",s.capitalize())
# print("casefold():", s2.casefold())
# print("center(10):", s.center(10))
# print("count('1'):", s.count('1'))
# print("encode():", s.encode())
# # print("endswith('world'):", s.endswith("world"))
# tab_str="world\tworld"
# print("expandtabs(10):",tab_str.expandtabs(10))
# print("find('world'):", s.find("world"))
# print("format():", "My name is {} and I am {} years old".format("Ali", 21))
# print("format():", "My name is {} and I am {} years old".format("Zain Ali",25))
# data = {"name":"zain ali ","age":21}
# print("format_map():","My name is {name} and I am {age} years old".format_map(data))
# print("index('world'):", s.index("world"))
# print("isalnum() on 'Hello123':", s4.isalnum())
# print("isalpha() on 'Hello':", s2.isalpha())                    
# print("islower() on 'hello':", "hello".islower())
# print("isnumeric() on '12345':", s3.isnumeric())

# print("isupper() on 'HELLO':", "HELLO".isupper())
s = "  Hello World  "
s2 = "python is fun"
words = ["Python", "is", "awesome"]
# print("Original String:", s)
# print("join():","-".join(words))
# print("lower():", s2.upper())
# # print("lstrip():", s.lstrip())
# print("replace():", s2.replace("fun", "powerful"))
print("rsplit():", s2.rsplit(" ", 2))