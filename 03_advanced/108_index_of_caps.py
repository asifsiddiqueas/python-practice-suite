"""
Python program to create a function that takes a single string as argument and returns an ordered list containing the indices of all capital letters in the string...

Examples:
    index_of_caps("eDaBiT") -> [1, 3, 5]
    index_of_caps("eQuINoX") -> [1, 3, 4, 6]
    index_of_caps("determine") -> []
    index_of_caps("STRIKE") -> [0, 1, 2, 3, 4, 5]
    index_of_caps("sUn") -> [1]
"""


def index_of_caps(word: str) -> list[int]:
    return [i for i, char in enumerate(word) if char.isupper()]


if __name__ == "__main__":
    # Output from the defined function
    for sample in ("eDaBiT", "eQuINoX", "determine", "STRIKE", "sUn"):
        print(f"Capital indices for '{sample}': {index_of_caps(sample)}")