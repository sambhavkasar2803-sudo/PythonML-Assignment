#Write a lambda function which acceptes one number and returns cube of that number.


def main():
    cube = lambda No : No **3

    num = (int(input("Enter the number : ")))

    print(cube(num))


if __name__ == "__main__":
    main()