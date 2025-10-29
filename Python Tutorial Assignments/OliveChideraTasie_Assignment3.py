# 1. '''Using the concept of for loop, do a multiplication table from one to twelve i.e. over the range 1, 13
# '''

x = range(1,13)
for item in x:
    for item2 in x:
        answer = item*item2
        print(f"{item} x {item2} = {answer:>4d}", end='')
    print()



# 2. Using the concept of while loop, write the code for a password checker. The code will initialize a 
# password and allow the user to input a password into the system, while the users password does not 
# match the already initialized one after three attempt, the user will receiver a message to try again 
# later but if the users password matches the initialized password before the maximum attempt is exhausted, 
# the user receives a login successful message.

password = 23230
attempts = 2


get_password = int(input("Enter a password: "))

while attempts > 0:   
    if get_password != password:
        print("Try again")
        attempts = attempts - 1
        get_password = int(input("Enter a password: "))
        if attempts == 0:
            print("Try again later")
    else:
        print("Login successful")
        break
