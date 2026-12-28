#Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.

from functools import reduce

def main():
    Addition = lambda A,B : A if A > B else B

    Data = [13,68,90,45,63,24]

    print("Input data : ",Data)

    RData = reduce(Addition, Data)
    
    print("Data after reduce : ", RData)

if __name__ =="__main__":
    main()