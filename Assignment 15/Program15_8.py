#Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

def main():

    div_check = lambda No: No % 3 == 0 and No % 5 == 0

    Data = [1, 3, 5, 10, 15, 20, 25, 30, 45, 50]

    print("Input data : ", Data)

    FData = list(filter(div_check, Data))

    print("Data after filter : ", FData)


if __name__ == "__main__":
    main()