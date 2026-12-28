#Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

def main():
    even = lambda No: No % 2 == 0
    
    Data = [21, 22, 23, 24, 25, 26, 27, 28, 29, 30]

    print("Input data : ", Data)

    
    FData = list(filter(even, Data))
    count = len(FData)

    print("Data after filter : ", FData)
    print("Count of even numbers : ", count)


if __name__ == "__main__":
    main()