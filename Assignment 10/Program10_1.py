
def MultiplicationTable(Value):
        for i in range (1,11):
           print(Value, "*" , i ,"=" , Value*i) 
            

def main():
    num=int(input("Enter a number:"))

    print("Multiplication Table:")

    MultiplicationTable(num)
    

if __name__ =="__main__":
    main()
