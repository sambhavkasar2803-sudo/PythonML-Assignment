
#Write a lambda function which acceptes one number and returns square of that number.


def main():
    square = lambda No : No **2

    num = (int(input("Enter the number : ")))

    print(square(num))


if __name__ == "__main__":
    main()
