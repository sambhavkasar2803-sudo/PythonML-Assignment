
#Write a lambda function using map() which accepts a list of numbers and returns a list of square of each number.

def main():
    Data = [11,12,13,14,15]

    print("Input data : ",Data)

    square = lambda No : No ** 2

    MData = list(map(square,Data))

    print("Data after map : ",MData)

if __name__ == "__main__":
    main()
