#Write a program which accepts one number and prints its factors.
def DisplayFactors(num):
    for i in range(1, num + 1):
        if num % i == 0:
            print(i, end=" ")


def main():
    num = int(input("Enter a number: "))

    if num > 0:
        DisplayFactors(num)
    else:
        print("Enter a positive number")


if __name__ == "__main__":
    main()
