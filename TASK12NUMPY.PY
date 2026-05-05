# # Q1. 1D Array Creation
# import numpy as np

# arr = np.arange(10, 51)  # integers from 10 to 50 inclusive
# even_numbers = arr[arr % 2 == 0]
# print("Array:", arr)
# print("Even Numbers:", even_numbers)

# # Q2. Basic Indexing (1D Array)
# import numpy as np

# arr = np.array([5, 10, 15, 20, 25, 30])
# print("2nd element:", arr[1])
# print("4th element:", arr[3])
# print("Last element (positive):", arr[5])
# print("Last element (negative):", arr[-1])

# # Q3. 2D Array Indexing
# import numpy as np

# arr = np.array([[1, 2, 3],
#                 [4, 5, 6],
#                 [7, 8, 9]])
# print("Element 8:", arr[2, 1])

# # Q4. Row and Column Extraction (2D Array)
# import numpy as np

# arr = np.array([[1, 2, 3],
#                 [4, 5, 6],
#                 [7, 8, 9]])
# second_row = arr[1, :]
# third_column = arr[:, 2]

# print("Second Row:", second_row)
# print("Third Column:", third_column)

# # Q5. Array Slicing (1D)
# import numpy as np

# arr = np.array([2, 4, 6, 8, 10, 12, 14, 16])
# result = arr[1::2]  # every second element starting from index 1
# print(result)

# # Q6. Negative Slicing
# import numpy as np

# arr = np.array([2, 4, 6, 8, 10, 12, 14, 16])
# result = arr[-3:]  # last 3 elements
# print(result)

# # Q7. 2D Array Slicing
# import numpy as np

# arr = np.array([[11, 12, 13, 14],
#                 [21, 22, 23, 24],
#                 [31, 32, 33, 34],
#                 [41, 42, 43, 44]])

# subarray = arr[1:3, 1:3]
# print(subarray)

# # Q8. Fancy Indexing (1D Array)
# import numpy as np

# arr = np.array([100, 200, 300, 400, 500])
# result = arr[[0, 2, 4]]
# print(result)

# # Q9. Fancy Indexing (2D Array)
# import numpy as np

# arr = np.array([[10, 20, 30],
#                 [40, 50, 60],
#                 [70, 80, 90]])

# result = arr[[0, 1, 2], [0, 1, 2]]  # diagonal elements
# print(result)

# # Q10. Logical Indexing (1D Array)
# import numpy as np

# arr = np.array([3, 7, 11, 15, 19, 23])
# result = arr[arr > 10]
# print(result)