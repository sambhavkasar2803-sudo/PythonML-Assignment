#Write a program which accepts one number and prints sum of digits.


def SumDigits(num):
    num = abs(num)
    sum = 0

    while num > 0:
        digit = num % 10
        sum = sum + digit
        num = num // 10

    return sum


def main():
    num = int(input("Enter a number: "))
    result = SumDigits(num)
    print("Sum of digits:", result)


if __name__ == "__main__":
    main()
