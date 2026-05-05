# import pandas as pd

# # Given Series
# df = pd.Series([5, 15, 25, 35, 45], index=['x', 'y', 'z', 'w', 'v'])

# # 1. Access the value at label 'w'
# val_w = df['w']
# print("Value at 'w':", val_w)

# # 2. Select all values greater than 20
# greater_than_20 = df[df > 20]
# print("Values greater than 20:\n", greater_than_20)

# # 3. Return the sum of values at labels 'y' and 'z'
# sum_yz = df['y'] + df['z']
# print("Sum of y and z:", sum_yz)

# # Q#2

# import pandas as pd

# # DataFrame
# data = {
#     'Name': ['Anna', 'Ben', 'Chris', 'Diana'],
#     'Age': [22, 29, 24, 32],
#     'City': ['Berlin', 'Madrid', 'Berlin', 'Paris']
# }
# df = pd.DataFrame(data)

# # Filtering with multiple conditions
# result = df[(df['City'] == 'Berlin') & (df['Age'] < 25)]
# print(result)



# Q#3

# import pandas as pd

# data = {
#     'Name': ['Anna', 'Ben', 'Chris', 'Diana'],
#     'Age': [22, 29, 24, 32],
#     'City': ['Berlin', 'Madrid', 'Berlin', 'Paris']
# }
# df = pd.DataFrame(data)

# result = df.loc[df['Age'] > 25, ['Name', 'City']]
# print(result)

# Q#4
# import pandas as pd

# # DataFrame
# data = {
#     'Product': ['Laptop', 'Tablet', 'Phone'],
#     'Price': [1000, 500, 800],
#     'Stock': [50, 30, 100]
# }
# df = pd.DataFrame(data)

# # Extract Price of the third product using iloc
# price_third = df.iloc[2, 1]   # row index 2 (third row), column index 1 (Price)
# print(price_third)
