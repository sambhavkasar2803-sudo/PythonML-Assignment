#Write a lambda function which accepts two numbers and returns multiplication.

def main():

    Multiplication = lambda A,B : A * B

    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter first number : "))

    ret = Multiplication(value1,value2)

    print("Multiplication is : ",ret)

if __name__ == "__main__":
    main()    