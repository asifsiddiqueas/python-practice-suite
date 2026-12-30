# Write a python program that takes a number from the user and prints its multiplication table from 1 to 10.

number = int(input("Enter your number: "))

for i in range(1,11):
    print(f"{number} X {i} = {number*i}")