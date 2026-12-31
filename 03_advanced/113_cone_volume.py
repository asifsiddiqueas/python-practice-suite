"""
Python program to create a function that takes the height and radius of a cone as arguments and returns
the volume of the cone rounded to the nearest hundredth.

Formula:
    V = (1 / 3) * pi * r^2 * h

Examples:
    cone_volume(3, 2) -> 12.57
    cone_volume(15, 6) -> 565.49
    cone_volume(18, 0) -> 0
"""

import math

def cone_volume(height: float, radius: float) -> float:
    if height < 0 or radius < 0:
        raise ValueError("Height and radius must be non-negative.")
    volume = (math.pi * (radius**2) * height) / 3
    return round(volume, 2)


if __name__ == "__main__":
    cases = (
        (3, 2),
        (15, 6),
        (18, 0),
    )
    for height, radius in cases:
        print(f"Cone volume (h={height}, r={radius}): {cone_volume(height, radius)}")