# break
# continue
# list1 = [3,-1,6,7,-5,0,4,-2]
# for i in list1:
#     if i >= 0:
#         print(i)
#         break

# list1 = [3,-1,6,7,-5,0,4,-2]
# for i in list1:
#     print("there's an error")
#     if i >= 0:
#         break

# list1 = [3,-1,6,7,-5,0,4,-2]
# for i in list1:
#     if i > 0:
#         print(i)
#         break

# list1 = [3,-1,6,7,-5,0,4,-2]
# for i in list1:
#     if i >= 0:
#         print(i)
#         continue

# list1 = [3,1,6,7,-5,0,4,-2]
# for i in list1:
#     if i > 0:
#         print(i)
#     elif i == 0:
#         print("Not accepted")
#         continue
#     elif i < 0:
#            print("there is an error")
#            break

# mylist = []
# mylist.append(list1)
# print(mylist)

# list1 = [3,1,6,7,-5,0,4,-2]
# mylist = []
# for i in list1:
#     if i > 0:
#         mylist.append(i)
#     elif i == 0:
#         continue
#     elif i < 0:
#         continue 
# print(mylist)

# not correct yet... work on it olive
# myList1 = (int(input("enter odd numbers:")))
# myList2 = []
# for i in myList1:
#     if i%2 == 0:
#       myList2.append(i)
# print(myList2)

# functions
# system function (python)
# def (own created function)
# def greet ():
#   print("Hello")
# greet()

# name = input("name:")
# def greet_user(name):
#   print(f"Hello, {name}! Nice to meet you")
# greet_user(name)

# def multi(n,m): #takes two numbers n and m
#     '''This is for Multiplication'''
#     print(n*m)

# multi(3,5)

# a = 3
# b = 4
# def multi(n,m): #takes two numbers n and m
#     print(n*m)

# multi(a,b)

# # def multi(n,m): #takes two numbers n and m
# #     print(n*m)

# # multi(5) #error

# def multi(n,m = 12): #takes two numbers n and m
#     print(n*m)

# multi(5)
# def People_Names (Names):
#     print(f"this is a guys name: {Names}")
# People_Names("Uche")


# def greet_user(name):
#   return f"Hello, {name}! Nice to meet you"
# greet_user("Olive")


# def fruits (fruit1,fruit2):
#    return(f"I like {fruit1}. But I love {fruit2}")
# fruits("Banana", "Udara")
# x = fruits("Banana", "Udara")
# # print(list[x]) #None until we returned it instead of print
# print(f"The fruit I love is in {x}") #None until returned

# def add(n,m):
#    return n + m
# add(2,8)

# y = add(2,6)
# print (y)

# a function that calculates discount and prints the selling price
# price #percentage
# def discount (price,percentage):
#     d = price * percentage/100
#     selling_price = price - d
#     return selling_price
# discount(400,20)
# SP = discount(400,20)
# print(SP)

# price = 2000
# def discount (price,percentage):
#     d = price * percentage/100
#     selling_price = price - d
#     return selling_price
# discount(price,20)
# SP = discount(price,20)
# print(SP)
# print(price)

# function that accepts any number/type of arguments
# variable argument (*arg)
# def arg (*args):  #args-arguments (*args  means to accept any type and number of arguments)
# def add (*numbers):
#     total = sum(numbers)
#     return total
# add(10,20,30)
# y = add(10,20,30)
# print(y)

# keyword argument (**) functions (KWargs)
# dictionary data (Key:Value)
# example: dinfine a function called 'user profile', in the paramenter use a keyword argument (**)
# (**) to represent the details of the person.
# def User_profile(**details):
#     Profile ={}
#     for key, value in details.items():
#       Profile[key] = value
#     return Profile

# User = User_profile(name = "Olive", age = 25, gender = "gender", nationality= "Nigeria")
# print(User)

def get_age(Name):
  user_age = input("How old are you? ")
  return f"{Name}, you are {user_age} old."
# print(get_age("Olive"))
# get_age("Olive")