#Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.

def main():
    Data = [21,22,23,24,25,26,27,28,29,30]

    print("Input data : ",Data)

    square = lambda No : No % 2 == 0

    FData = list(filter(square,Data))

    print("Data after map : ",FData)

if __name__ == "__main__":
    main()