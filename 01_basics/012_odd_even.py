# Python program to check if a number is odd or even.

number = float(input("Enter your Number: "))

if number.is_integer():

    if number%2 == 0:
        print(number, "is an Even number")
    else:
        print(number, "is an odd number")
else:
    print("This is neither odd nor even number")