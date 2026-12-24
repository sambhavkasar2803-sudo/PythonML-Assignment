
ChkGreater= lambda no1,no2:(no1>no2)

def main():
    num1=int(input("Enter First Number :"))
    num2=int(input("Enter Second Number :"))
    
    result=ChkGreater(num1,num2)

    if (result==True):
       print("Greater No is:" ,num1)
    else:
        print("Greater No is:" ,num2)

if __name__ == "__main__":
    main()
