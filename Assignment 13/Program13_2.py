#Write a program which accepts radius of circle and prints area of circle.

import math


def circle_area(radius):
    area = math.pi * (radius ** 2)
    print(f"Area of circle: {area:.2f}")


def main():
    radius = float(input("Enter radius of circle: "))
    circle_area(radius)


if __name__ == "__main__":
    main()