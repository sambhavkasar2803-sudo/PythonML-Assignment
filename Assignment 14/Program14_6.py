#Write a lambda function which acceptes one number and returns True if number is odd otherwise false.


def main():
    odd = lambda No : No % 2 != 0

    num = (int(input("Enter number : ")))

    result = odd(num)

    print("Odd number is : ", result)

if __name__ == "__main__":
    main()