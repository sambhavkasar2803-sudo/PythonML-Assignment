
# Write a program which accepts length and width of rectangle and prints area.

def rectangle_area(length, width):
    area = length * width
    print(f"Area of rectangle: {area}")


def main():
    length = float(input("Enter length of rectangle: "))
    width = float(input("Enter width of rectangle: "))
    rectangle_area(length, width)


if __name__ == "__main__":
    main()
