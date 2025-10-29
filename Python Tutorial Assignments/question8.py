# Write three functions using nested loops:

# 1. print_right_triangle(rows) - prints right triangle of stars
#    Example (rows=4):
#    *
#    **
#    ***
#    ****

# 2. print_pyramid(rows) - prints centered pyramid
#    Example (rows=3):
#      *
#     ***
#    *****

# 3. print_number_pyramid(rows) - prints number pyramid
#    Example (rows=3):
#    1
#    12
#    123

rows = 4
for i in range(rows + 1):
    for j in range(i):
        print("*", end=" ")
    print()

rows = 3
for i in range(rows):
    for j in range(rows - i - 1):   # spaces before stars
        print(" ", end="")
    for k in range(2 * i + 1):      # stars
        print("*", end="")
    print()


rows = 3
for i in range(rows + 1):
    for j in range(1, i):
        print(j, end="")
    print()


