# Write a python program that reverses an integer without converting it into a string.
# Ex: 1234 -> 4321

number = int(input("Enter your number: "))

reversed_number = 0

while number > 0:
    digit = number % 10
    reversed_number = reversed_number * 10 + digit
    number = number // 10

print(reversed_number)