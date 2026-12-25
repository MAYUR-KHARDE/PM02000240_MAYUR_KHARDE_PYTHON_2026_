# 2. Write a program which accepts one number and prints count of digits in that number.

def CheckLength(Num):
    NumString=str(Num)
    return len(NumString)

def main():
    Num=int(input("Enter The Number : "))
    Ans=CheckLength(Num)
    print("The length of the Number is",Ans)

if __name__=="__main__":
    main()