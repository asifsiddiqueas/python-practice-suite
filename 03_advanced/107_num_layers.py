"""
Python program to create a function that returns the thickness (in meters) of a piece of paper after
folding it n number of times. The paper starts off with a thickness of 0.5mm.

Examples:
    num_layers(1) -> "0.001m"
    num_layers(4) -> "0.008m"
    num_layers(21) -> "1048.576m"
"""


def num_layers(n: int) -> str:
    thickness_meters = 0.0005 * (2**n)
    return f"{thickness_meters:g}m"


if __name__ == "__main__":
    # Output from the function
    for folds in (1, 4, 21):
        print(f"Thickness after {folds} folds: {num_layers(folds)}")