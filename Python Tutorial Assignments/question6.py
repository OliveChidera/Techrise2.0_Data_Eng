# Write a function print_multiplication_table(number, upto=10) that:

# • Takes a number and optional 'upto' parameter (default 10)
# • Prints multiplication table for that number
# • Format: "5 × 1 = 5"

# Use a for loop with range()
def print_multiplication_table(number, upto = 10):
    # number = 2
    # upto = 10
    for i in range(upto):
        i * number
        print(f"{number} x {i+1} = {number * (i+1)}")
    

print_multiplication_table(5,10) 