# Write a function is_prime(number) that:

# • Uses a while loop to check if number is prime
# • Returns True if prime, False otherwise
# • A prime number is only divisible by 1 and itself

# Then write find_primes(start, end) that:
# • Finds all prime numbers between start and end
# • Returns them as a list

range(1,20)


def is_prime(number):
    #numbers less than 2 are not prime
    if number < 2:
        return False
    divisor = 2  #start checking from 2
    while divisor < number:
        if number % divisor == 0:  #if divisible evenly, not prime
            return False
        divisor += 1  #move to the next possible divisor
    return True  #no divisors found, so it is prime
    



def find_primes(start, end):
    primes = []  #list to store prime numbers
    number = start

    while number <= end:
        if is_prime(number):  #check if current number is prime
            primes.append(number)
        number += 1  #move to the next number

    return primes


# Test the function
print(find_primes(1, 20))
