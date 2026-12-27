"""
Using list comprehensions, create a function that finds all even numbers from 1 to
the given number.

Examples:
    find_even_nums(8) -> [2, 4, 6, 8]
    find_even_nums(4) -> [2, 4]
    find_even_nums(2) -> [2]
"""


def find_even_nums(num: int) -> list[int]:
    return [n for n in range(1, num + 1) if n % 2 == 0]


if __name__ == "__main__":
    # Output from the function
    for limit in (8, 4, 2):
        print(f"Even numbers up to {limit}: {find_even_nums(limit)}")