#Write a lambda function which accepts three numbers and returns largest number.

def main():

    LargeNum = lambda A,B,C : A if (A >= B and A >= C) else (B if B >= C else C)

    value1 = int(input("Enter the first number : "))
    value2 = int(input("Enter the second number : "))
    value3 = int(input("Enter the third number : "))

    num = LargeNum(value1,value2,value3)

    print("largest number is : ",num)

if __name__ == "__main__":
    main()