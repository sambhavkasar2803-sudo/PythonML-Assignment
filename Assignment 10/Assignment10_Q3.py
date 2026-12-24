def Factorial(No):
    Result = 1

    for i in range(1, No + 1):
        Result = Result * i

    return Result


def main():
    No = int(input("Enter the number :"))

    Ans = Factorial(No)
    print("Factorial is :", Ans)


if __name__ == "__main__":
    main()
