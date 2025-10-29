# 1. Write a code to do the following: the code takes in two numbers A and B. It then 
# subtracts B from A if A is greater than B with the message"A-B='A-B' " where 'A-B' is the 
# difference of A and B. If B is greater than A., it then subtracts A from B and gives the 
# message"B-A='B-A'" where 'B-A' the the difference between B and A. When both conditions are 
# negative, the program should give the corresponding message.

A = int(input("input number A:"))
B = int(input("input number B:"))


if A > B:
    print(f"{A-B} A-B")
elif B > A:
    print(f"{B-A} B-A")
else:
    print("both condions are negative")


# 2. Write a code to take in a string of any lenght.
# if there are spaces between words, they are removed.
# non alphabetical characters are also removed.
# if the index of a particular alphabet is even, the program converts
# it to a capital letter and if the index number is odd, it is
# converted to a small letter. the resulting string is then printed
# out. Note: Do not use any list when writing the code

string = input("Type your strings: ")

# #This is python = # #ThIsIsPyThOn #thisisapython



output = ''

string_index = 0

for i in string:

    if i.isalpha():

        if string_index % 2 == 0:
            output += i.upper()
        else:
            output += i.lower()
        string_index += 1

print(output)

# 3. Okoro and sons company recently advertised vacancies.
# The number of applicants are much and have to be pruned
# down while the successfull applicants are to be fixed in
# the following departments: Engineering, Admin, Customer
# Care and Security based on certain criteria. The company has 
# a policy of not employing people that are not up to 18 years. 
# Any man not up to 25 years old is placed in 
# Customer care department. Any woman below 31 years is also
# placed in the Customer care department. Any man below
# 45 years old is posted to the Engineering department.
# The rest of the women are posted to the Admin department.
# The rest of the men are recruited as security men. All successful applicants 
# should not exceed 50 years of age. 
# write a code to place all the personnel in their various
# departments accordingly immediately they make their 
# application(if they are eligible)
'''age bracket = 18-50
man<25 = Customercare
woman < 31 = customercare
man < 45 = Engineering department
woman>31 = Administrative dept
man>45 = security man

#man and Man
'''
gender = input("gender: ").lower()
age = int(input("age: "))

if age < 18 or age > 50:
    print("disqualified")
    exit()
if gender == "male" and age<25:
    print("Customer care Dept.")
elif gender == "female" and age <= 31:
    print("Customer care Dept.")
elif gender == "male" and age <= 45:
    print("Engineering Dept.")
elif gender == "female" and age > 31:
    print("Administrative Dept.")
elif gender == "male" and age > 45:
    print("Security Dept.")