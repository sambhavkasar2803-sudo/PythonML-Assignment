#Write a lambda function which acceptes one number and returns True if number is even otherwise false.


def main():
    even = lambda No : No % 2 == 0

    num = (int(input("Enter number : ")))

    result = even(num)

    print("Even number is : ", result)

if __name__ == "__main__":
    main()