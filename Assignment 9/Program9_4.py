
def Cube(Value):
    return Value*Value*Value

def main():
    num=int(input("Enter Your Number:"))
    result=Cube(num)
    print("Cube of Number is :" , result)

if __name__ == "__main__":
    main()
