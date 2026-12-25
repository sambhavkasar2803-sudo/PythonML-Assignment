#Write a program which accepts one number and prints that many numbers starting from 1.


def DisplayNumbers(num):
    for i in range(1, num + 1):
        print(i, end=" ")


def main():
    num = int(input("Enter a number: "))

    DisplayNumbers(num)


if __name__ == "__main__":
    main()
