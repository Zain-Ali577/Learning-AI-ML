# Numbers=(1,2,3,4,5,2,3,4,4,4,)
# print ("Orignal tuples:", Numbers)
# print("count (4):", Numbers.count(4))
# print("index(2):", Numbers.index(2))

# # Define sets
# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7}

# print("Original set1:", set1)
# print("Original set2:", set2)

# # 1. add()
# set1.add(10)
# print("add(10):", set1)

# # 2. clear()
# copy_set = set1.copy()   # backup before clearing
# set1.clear()
# print("clear():", set1)

# # Restore set1 from backup
# set1 = copy_set.copy()

# # 3. copy()
# new_set = set1.copy()
# print("copy():", new_set)

# # 4. difference()
# print("difference(set2):", set1.difference(set2))

# # 5. difference_update()
# set1.difference_update(set2)
# print("difference_update(set2):", set1)

# # Reset set1 again for next examples
# set1 = {1, 2, 3, 4, 5}

# # 6. discard()
# set1.discard(3)   # removes 3 if present
# print("discard(3):", set1)

# # 7. intersection()
# print("intersection(set2):", set1.intersection(set2))

# # 8. isdisjoint()
# print("isdisjoint(set2):", set1.isdisjoint(set2))

# # 9. pop()
# removed_item = set1.pop()
# print("pop():", removed_item, "->", set1)

# # 10. remove()
# set1.remove(2)
# print("remove(2):", set1)

# # 11. union()
# print("union(set2):", set1.union(set2))
