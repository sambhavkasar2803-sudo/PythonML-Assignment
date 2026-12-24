def DisplayTable(No):
    for i in range(1, 11):
        print(No * i, end=" ")


def main():
    No = int(input("Enter the number :"))

    DisplayTable(No)


if __name__ == "__main__":
    main()
