#Write a program which accepts one number and prints that many numbers in reverse order.


def DisplayReverse(num):
    for i in range(num, 0, -1):
        print(i, end=" ")


def main():
    num = int(input("Enter a number: "))

    DisplayReverse(num)


if __name__ == "__main__":
    main()
