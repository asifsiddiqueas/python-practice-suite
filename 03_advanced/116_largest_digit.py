# Write a Python program that takes an integer from user and finds the largest digit in it...

def largest_digit(number: int) -> int:
    digits = str(abs(number))
    return max(int(digit) for digit in digits)

if __name__ == "__main__":
    
    user_input = int(input("Enter an Integer to get largest digit in it: "))
    print(f"The largest digit in {user_input} is {largest_digit(user_input)}")