#Write a program which accepts one number and prints reverse of that number.


def ReverseNumber(num):
    temp = abs(num)
    rev = 0

    while temp > 0:
        digit = temp % 10
        rev = rev * 10 + digit
        temp = temp // 10

    if num < 0:
        rev = -rev

    return rev


def main():
    num = int(input("Enter a number: "))
    result = ReverseNumber(num)
    print("Reverse:", result)


if __name__ == "__main__":
    main()
