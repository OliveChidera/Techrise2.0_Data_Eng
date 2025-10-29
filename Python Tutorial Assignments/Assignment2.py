import time   # for the 1-second delay

# Function to collect inputs into a list
def collect_list(list_name):
    items = []
    while True:
        entry = input(f"Enter an item for {list_name}: ")
        items.append(entry)
        done = input("Are you through? (yes/no): ").lower()
        if done == 'yes':
            break
    return items

# Collect the first list
print("Let's populate the first list.")
mylist1 = collect_list("myList1")

# Collect the second list
print("\nNow let's populate the second list.")
mylist2 = collect_list("myList2")

# Check if both lists have the same length
if len(mylist1) != len(mylist2):
    print("\nLength of lists don't match. Program terminating.")
else:
    print("\nLengths match. Proceeding", end="")
    for _ in range(3):
        time.sleep(1)
        print(".", end="")
    print("\n")

    # Create dictionary using list1 as keys and list2 as values
    result_dict = dict(zip(mylist1, mylist2))

    # Display the resulting dictionary
    print("Here is the dictionary created from both lists:")
    print(result_dict)