# Write a program demonstrating variable scope:

# 1. Create a global variable 'counter' initialized to 0
# 2. Create function increment_counter() that increments global counter
# 3. Create function get_counter() that returns current counter value
# 4. Create function reset_counter() that resets counter to 0

counter = 0 #global variable
# function increment_counter() that increment global counter
def increment_counter():
    global counter
    counter = counter + 1

# function get_counter that returns current counter value
def get_counter ():
    return counter

#function reset_counter() that resets counter to 0
def reset_counter():
    global counter
    counter = 0

# calling increment counter x5 using loop
for i in range (5):
    increment_counter()

print(get_counter())

reset_counter()
print(get_counter())