#Write a lambda function which acceptes two numbers and return minimum number.


def main():
    minimum = lambda a,b : a if a < b else b

    Value1 = (int(input("Enter first number : ")))
    Value2 = (int(input("Enter second number : ")))

    result = minimum(Value1,Value2)

    print("Minimum number is : ", result)

if __name__ == "__main__":
    main()