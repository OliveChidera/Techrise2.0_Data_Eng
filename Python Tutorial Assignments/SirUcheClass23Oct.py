# x = ["boy", "girl","man", "woman"]
# y = ["boy", "girl","man", "woman"]
# z = x 
# # print(x is y) '''x and y are different memory containers so they are not the same'''
# print(x is z) '''z and x are the same, as z is not an independent container, but a pointer to container x'''
# print(x==y) ''' == is an equal to operator, x and y have the same values so they are equal to each others value'''

# Membership operator
# fruits = ["apple", "banana", "cherry"]
# print ("banana" in fruits)
# print("apple" not in fruits)
# print("pineapple" in fruits)
# print("pineapple" not in fruits)

# Loops (For loop)
# breaks
'''fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)
    if x == "banana":
        break
# output = apple, banana

for x in fruits:
    
    if x == "banana":
        break
    print(x)
# output = apple'''
# continue statement
fruits = ["apple", "banana", "cherry"]
for x in fruits:
    
    if x == "banana":
      continue
    print(x)

for x in fruits:
    print(x)
    if x == "banana":
        continue

for x in fruits:
    if x == "banana":
        print(x)
        continue
    