# Write python that takes an integer and checks whether it is a prime number or not.

number = int(input("Enter your number: "))

if number <= 1:
    print(f"{number} is not a prime number")
else:
    for i in range(2, number):
        if number % i == 0:
            print(f"{number} is not a prime number")
            break
    else:
        print(f"{number} is a prime number")