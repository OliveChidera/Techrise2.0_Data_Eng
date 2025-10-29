# # Existing list of NINs already used
# old_Nin = [123456789, 987654321, 456123789, 789456123, 
#            123456789, 987654321, 456123780, 789456120, 789456123]

# # Take user input
# nin = int(input("Enter a number (NIN): "))
# name = input("Enter your name: ")

# # Check if the entered NIN already exists
# if nin in old_Nin:
#     print("Sorry, this NIN has already been used. You cannot participate again.")
# else:
#     # Add the new NIN to the list
#     old_Nin.append(nin)
    
#     # Generate a unique ID using name and last 3 digits of NIN
#     # name_ID = name[:3].upper()
#     # nin_ID = str(nin)[-3:]
#     # generate_id = name_ID + nin_ID

#     # print(f"Registration successful {name}! Your lottery ID is: {generate_id}")
#     print(old_Nin)

    #Assignment 3: Lottery Deduplication

def unique_lottery_entries():

    # 1. Sample data
    all_tickets_nins = [
        "123456789", "987654321", "111111111", "123456789",
        "222222222", "987654321", "333333333"
    ]
    print(f"Original list of tickets: {all_tickets_nins}")

    # 2. The core logic: convert list to a set to remove duplicates
    unique_nins_set = set(all_tickets_nins)

    # 3. Convert back to a list (optional)
    valid_lottery_entries = list(unique_nins_set)

    print(f"Valid (unique) entries: {valid_lottery_entries}")
    print("\n" + "=" * 30 + "\n")
print(unique_lottery_entries())