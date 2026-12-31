"""
This Triangular Number Sequence is generated from a pattern of dots that form a
triangle. The first 5 numbers of the sequence, or dots, are:
1, 3, 6, 10, 15.

Write a function that gives the number of dots with its corresponding triangle
number of the sequence.

Examples:
    triangle(1) -> 1
    triangle(6) -> 21
    triangle(215) -> 23220
"""


def triangle(n: int) -> int:
    if n < 0:
        raise ValueError("Triangle index must be non-negative.")
    return n * (n + 1) // 2


if __name__ == "__main__":
    for idx in (1, 6, 215):
        print(f"Dots for triangle({idx}): {triangle(idx)}")