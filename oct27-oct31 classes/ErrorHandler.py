# handling error using if statements
# Retirement age calculator
'''worker_age = input("Enter worker age: ")
if worker_age.isdigit():
    age = int(worker_age)
    retirement_age = age + 35
    print(retirement_age)
else:
    print("Sorry, Type age as digit")'''

#  Using exception to catch errors
# structure
'''
try:
    Risky action()
except:
    response
'''
# example

# try:
#     value = int(input("Enter a number: "))
#     result = 100 / value
#     print(result)
# # except ValueError:
# #   print("you must enter a valid number.")
# except:
#     print("invalid number")

# while it is without error handling response
# value = int(input("Enter a number: "))
# result = 100 / value
# print(result)

# # you can use multiple except statement to catch different types of error
# try:
#     value = int(input("Enter a number: "))
#     result = 100 / value
#     print(result)
# # except ValueError:
# #   print("you must enter a valid number.")
# except ZeroDivisionError:
#     print("You can't divide by zero")
# except ValueError:
#     print("invalid input: enter figures")
# # finally statement
# # '''is a statement that is used whether error was caught or not to make sure that our code runs regardless '''
# finally:
#     print("❤️❤️❤️❤️❤️")

# raise error method
# try:
#     worker_age = input("Enter worker age: ")
#     if not worker_age.isdigit():
#         raise ValueError ("Enter age in figure")
#     age = int(worker_age)
#     if not 18 <= age <= 25 :
#         raise ValueError ("Age not qualified")
# except ValueError as e:#as e - alias i.e AKA (nickname)
#     print(f"Enter correct information: {e}")
# else:
#     retirement_age = age + 35
#     print(f"Your retirement age is: {retirement_age} year old ")