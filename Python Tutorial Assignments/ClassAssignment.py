# Palindrome checker:
# A palindrome is a word, sentence, verse, or even number that reads the same backward or forward.
# Write a code that will take in a list and check if the individual items in the list is a palindrome.
# For each of the items in the list, it will print out in the following format:
# .........  is Palindrome (if the item is a palindrome) or
# ........... is not a palindrome(if the item is not palindrome)

# 2. Write a code to check if each item in the following list are palindrome

My_list = ['mummy', 'hannah', 'murder for a jar of red rum', 'mom', 'seagull', 
           'tomato', 'no lemon, no melon', 'some men interpret nine memos', 'madam' ' @huh@ ']

for item in My_list: 
    palindrome = ''.join(char.lower() for char in item if item.isalnum())

    if palindrome == palindrome[::-1]:
        print("Is a palindrome")
    else:
        print("Not a palindrome")

# explanation
# To answer the above question we need to loop through each item on the given list
#  First loop
# for item in My_lists:
# for the second loop, we need to join each string character and convert them to lower cases (if there is a need)
# then perform a loop through the item characters.
# for char in item if item.isalnum()
# then using an if statement check the list backward for palindromes.