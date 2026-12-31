"""
Python program to create a function that takes a list of strings and integers, and filters out the list
so that it returns a list of integers only.

Examples:
    filter_list([1, 2, 3, "a", "b", 4]) -> [1, 2, 3, 4]
    filter_list(["A", 0, "Edabit", 1729, "Python", 1729]) -> [0, 1729]
    filter_list(["Nothing", "here"]) -> []
"""


def filter_list(lst: list[int | str]) -> list[int]:
    seen: set[int] = set()
    result: list[int] = []
    for item in lst:
        if type(item) is int and item not in seen:
            seen.add(item)
            result.append(item)
    return result


if __name__ == "__main__":
    cases = (
        [1, 2, 3, "a", "b", 4],
        ["A", 0, "Edabit", 1729, "Python", 1729],
        ["Nothing", "here"],
    )
    for case in cases:
        print(f"Filtered integers for {case}: {filter_list(case)}")