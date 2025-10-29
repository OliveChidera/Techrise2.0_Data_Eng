# Functions to convert, celsius to fahrenheit, fahrenheit to celsius.
# fomular for convertion
# F = (C*9/5) + 32; C =(F-32)*5/9
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
print(celsius_to_fahrenheit(0))

def fahrenheit_to_celsius (fahrenheit):
    return (fahrenheit - 32)*5/9
print(fahrenheit_to_celsius(98.6))