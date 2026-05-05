# # Original dictionary
# student = {"name": "Ali", "age": 21, "grade": "A"}
# print("Original dictionary:", student)

# # 1. clear()
# copy_dict = student.copy()   # backup
# student.clear()
# print("clear():", student)

# # Restore for next examples
# student = copy_dict.copy()

# # 2. copy()
# new_dict = student.copy()
# print("copy():", new_dict)

# # 3. fromkeys()
# keys = ["id", "name", "age"]
# new_dict2 = dict.fromkeys(keys, None)  # default value = None
# print("fromkeys():", new_dict2)

# # 4. get()
# print("get('name'):", student.get("name"))
# print("get('city', 'Not Found'):", student.get("city", "Not Found"))

# # 5. items()
# print("items():", student.items())

# # 6. keys()
# print("keys():", student.keys())

# # 7. pop()
# student.pop("age")
# print("pop('age'):", student)

# # Restore again
# student = {"name": "Ali", "age": 21, "grade": "A"}

# # 8. popitem()
# student.popitem()  # removes last inserted item
# print("popitem():", student)

# # Restore again
# student = {"name": "Ali", "age": 21, "grade": "A"}

# # 9. setdefault()
# print("setdefault('grade'):", student.setdefault("grade", "B"))
# print("setdefault('city', 'Lahore'):", student.setdefault("city", "Lahore"))
# print("After setdefault():", student)

# # 10. update()
# student.update({"age": 22, "grade": "A+"})
# print("update({'age': 22, 'grade': 'A+'}):", student)

# # 11. values()
# print("values():", student.values())

STUDENTS={"name":"zain ali ", "age":25, "grade":"A"} 
copy_dict= STUDENTS.copy()
STUDENTS.clear()
print("clear of all value in dict:",STUDENTS)
STUDENTS=copy_dict.copy()
new_dict = STUDENTS.copy()
print("copy of dict:",new_dict)