# Write a Python program that takes an integer and calculates the sum of its digits.

number = abs(int(input("Enter your number: ")))
original_number = number

total = 0

if number == 0:
    print(f"The sum of the digits of {original_number} is {total}")

else:
    while number > 0:
        digit = number % 10
        total = total +digit
        number = number // 10
    print(f"The sum of the digits of {original_number} is {total}")