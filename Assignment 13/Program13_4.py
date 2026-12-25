#Write a program which accepts one number and prints binary equivalent.

def print_binary(num):
    if num == 0:
        binary = "0"
    elif num > 0:
        binary = bin(num)[2:]
    else:
        binary = "-" + bin(abs(num))[2:]
    print(f"Binary equivalent: {binary}")


def main():
    num = int(input("Enter a number: "))
    print_binary(num)


if __name__ == "__main__":
    main()