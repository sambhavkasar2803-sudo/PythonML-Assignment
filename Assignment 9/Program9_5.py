
CheckDivisible =lambda Value:((Value % 3 == 0) and (Value % 5 == 0))
         
def main():
    num=int(input("Enter Your number:"))
    result=CheckDivisible(num)
    if(result==True):
        print(num,"is divisible by 3 & 5")
    else:
        print(num,"is not divisible by 3 & 5")

if __name__=="__main__":
    main()
