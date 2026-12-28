#Write a lambda function which accepts one number and returns True if divisible by 5.

def main():

    check = lambda No : No % 5 == 0

    num = int(input("Enter the number : "))

    print(check(num))

if __name__ == "__main__":
    main()
    
    