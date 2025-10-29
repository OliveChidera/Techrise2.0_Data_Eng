# error Handling continued
# open user form
# try:
#     user_data = open("data.txt", "r")
#     content = user_data.read()
# except FileNotFoundError:
#     print("File not found.")
# finally:
#     print("Closing file...")

# Even number collection (error handling)
# evenNum = [] #empty list
# while True:
#     try:
#         userNum = input("input a number: ") #getting inputs from user
#         if not userNum.isdigit(): #if user inputs words
#             raise ValueError ("Error:input a digit")
#         new_User_Num = int(userNum)
#         if new_User_Num < 2:
#             raise ValueError ("number must be grater than 2")
#     except ValueError as e:
#         print(f"invalid input❌{e}")
#         break
#     else:
#         if new_User_Num % 2 == 0:
#             evenNum.append(new_User_Num)
#             print(f"\nsucessful")
#             print(evenNum)

# word = "programming"
# print(type(word))

# creation custom exception class - using our even number collection example
# creating class of error
class ZeroError (Exception):
    '''This is the error raised if the number is zero'''
    pass
evenNum = [] #empty list
while True:
    try:
        userNum = input("input a number: ") #getting inputs from user
        if not userNum.isdigit(): #if user inputs words
            raise ValueError ("Error:input a digit")
        new_User_Num = int(userNum)
        if new_User_Num == 0:
            raise ZeroError ("number must be grater than 0")
    except ValueError as e:
        print(f"invalid input❌{e}")
    except ZeroError as z:
        print(f"zero is not accepted {z}")
        break
    else:
        if new_User_Num % 2 == 0:
            evenNum.append(new_User_Num)
            print(f"\nsucessful")
            print(evenNum)