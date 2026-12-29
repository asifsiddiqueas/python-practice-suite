# Write a python program to take three numbers as input and print the largest number without using python's built in max() function

number1 =float(input("Enter your first number: "))
number2 =float(input("Enter your second number: "))
number3 =float(input("Enter your third number: "))

# Stores numbers in the list:
# numbers = [number1, number2, number3]

# # Using in built max function as maximum variable
# maximum = max(numbers)

# print("The Maximum number is: ", maximum)

if number1 >= number2 and number1 >= number3:
    print(f"First number: {number1} is the largest number ")

elif number2 >= number1 and number2 >= number3:
    print(f"Second number: {number2} is the largest number ")
else:
    print(f"Third number: {number3} is the largest number ")