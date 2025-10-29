# CONTROL STATEMENTS
# sequential structures
# y = 10
# x = 5
# z = y+x
# print(z)

# CONDITONAL CONTROL (IF,ELIF,ELSE)
''' Structure for conditional statements
keywords,condition:
    instruction to be executed
'''
# x = 10
# y = 3
# if y <= 2:
#     print(x+y)
# else:
#     print(x*y)

# int1 = int(input("Please enter the number: "))
# if 10>= int1 <= 20:
#     print("you won a car")
# else:
#     print("try again")

# int1 = int(input("Please enter the number: "))
# if 20>= int1 <= 10:
#     print("you won a car")
# elif 40>= int1 <=50:
#     print("you have won a van")
# else:
#     print("Try again")

# ITERATIVE CONTROL: repetetion over and over again until a condition is met.
'''LOOPS (FOR AND WHILE LOOPS)'''
'''
FOR: when the number of iteration is known
WHILE: when the number of iteration is not known'''
# FOR LOOP
   # x = range(5)
   # for n in x:
   #     print(n)

# list1 = ["mango", "orange", "guava", "apple", "pineapple"]
# for fruit in list1:
#     # print(list1)
#     # print(fruit)
#     # print(f"I like {fruit}")
#     print(f"I like {fruit}\n")

'''x = 5728725
for item in x:
    print()'''

# myDict = {
#     "Name" : ["Ada","Olive", "Debbie"],
#     "Age" : [12,25,18],
#     "Class" : ["Junior", "Senior", "Junior"],
#     "Score" : [54,75,40]
# }
myDict = {
    "Name" : "Debbie",
    "Age" : 18,
    "Class" : "Junior",
    "Score" : [54,75,40,100]
}
'''for n in myDict:
    print(n)'''
'''for n in myDict.values():
    print(n)'''

'''for n in myDict.items():
    print(n)'''

'''Multiplication Table using FOR-LOOP'''
x = range(1,13)
for item in x: 
    print(f"{item}x{2}")
    print(item * 2)

for item in x:
    for item2 in x:
        print(f"{item} x {item2} = {item*item2}")
    print()

# row = 5
# for i in range(row):
#     for j in range(i):
#         print("^", end = " ")
#     print()
'''end is used when you want every item of a code to be on the same line'''
# for i in range(5):
#     # print(i)
#     print(i, end = " ")

# WHILE LOOP
# count = 0
# while count <= 5:
#     print("God is good")
#     count += 1
    
  

