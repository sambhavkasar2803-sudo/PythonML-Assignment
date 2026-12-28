#Write a lambda function which acceptes two numbers and return maximum number.


def main():
    maximum = lambda a,b : a if a > b else b

    Value1 = (int(input("Enter first number : ")))
    Value2 = (int(input("Enter second number : ")))

    result = maximum(Value1,Value2)

    print("Maximum number is : ", result)

if __name__ == "__main__":
    main()