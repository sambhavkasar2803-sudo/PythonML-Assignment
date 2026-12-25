#Write a program which accepts one number and checks whether it is palindrome or not.


def CheckPalindrome(num):
    temp = num
    rev = 0

    while temp > 0:
        digit = temp % 10
        rev = rev * 10 + digit
        temp = temp // 10

    if num >= 0 and num == rev:
        return True
    else:
        return False


def main():
    num = int(input("Enter a number: "))

    if CheckPalindrome(num):
        print("Palindrome")
    else:
        print("Not Palindrome")


if __name__ == "__main__":
    main()
