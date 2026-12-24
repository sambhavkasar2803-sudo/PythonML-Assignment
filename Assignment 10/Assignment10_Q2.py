def SumNatural(No):
    Result = 0

    for i in range(1, No + 1):
        Result = Result + i

    return Result


def main():
    No = int(input("Enter the number :"))

    Ans = SumNatural(No)
    print("Sum is :", Ans)


if __name__ == "__main__":
    main()
