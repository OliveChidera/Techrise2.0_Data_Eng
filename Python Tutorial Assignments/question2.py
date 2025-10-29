# Creating a module that calculates the following:
# 1. calculate_mean(numbers) - returns average
# 2. calculate_median(numbers) - returns median
# 3. calculate_range(numbers) - returns max - min
# 4. calculate_sum(numbers) - returns sum of all numbers


# formula for calculating mean
'''sum of numbers/length of numbers'''
# formular for calculating median
'''1. sort numbers in ascending order 
2.check if length of numbers = even 
3. if even, (mid1 + mid2) / 2 = median
4. if odd, mid num = median'''
# formular for calculating range
''' maximum number - minimium'''
# formular for calculating sum
''' sum(numbers)'''

def calculate_mean(numbers):
    return sum(numbers)/len (numbers)



def calculate_median(numbers):
    sorted_list = sorted(numbers)
    n = len(sorted_list)
    mid = n // 2

    if n % 2 == 0:
        return (sorted_list[mid] + sorted_list[mid -1]) / 2
    else:
        return sorted_list[mid]
    


def calculate_range(numbers):
    return max(numbers) - min(numbers)



def calculate_sum(numbers):
    return sum(numbers)
