# LAMBDA
# Using lambda functions with filter() and map():

# 1. Create a lambda to filter even numbers from [1,2,3,4,5,6,7,8,9,10]
# 2. Create a lambda to square all numbers in the list
# 3. Create a lambda to filter numbers greater than 50 from squared list

numbers = [1,2,3,4,5,6,7,8,9,10]
lambda x: x % 2 == 0
filtered_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(filtered_numbers)

lambda x: x**2
squared_numbers = list(map(lambda x: x**2, numbers))
print(squared_numbers)

lambda x: x>50 
numbers2 = squared_numbers = list(map(lambda x: x**2, numbers))
numGreaterThan5 = list(filter(lambda x: x > 50, numbers2))
print(numGreaterThan5)