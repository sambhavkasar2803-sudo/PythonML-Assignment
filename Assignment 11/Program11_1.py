
#Write a program which accepts one number and checks whether it is prime or not.


def CheckPrime(num):
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True


def main():
    num = int(input("Enter a number: "))

    if CheckPrime(num):
        print("Prime Number")
    else:
        print("Not Prime Number")


if __name__ == "__main__":
    main()
