#Write a lambda function which acceots two numbers and returns addition.

def main():
    Addition = lambda A,B : A + B

    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    result = Addition(Value1,Value2)

    print("Addition is : ",result)

if __name__ == "__main__":
    main()    