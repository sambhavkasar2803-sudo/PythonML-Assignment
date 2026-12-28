#Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.
def main():
    length_check = lambda Text: len(Text) > 5

    Data = ["apple", "banana", "cat", "elephant", "dog", "python", "hi", "programming"]

    print("Input data : ", Data)

    FData = list(filter(length_check, Data))

    print("Data after filter : ", FData)

if __name__ == "__main__":
    main()