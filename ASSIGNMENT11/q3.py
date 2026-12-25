# 3. Write a program which accepts one number and prints sum of digits.

def SumOfDigits(Num):
    Sum=0
    lst=[int(x) for x in str(Num)]
    for i in lst:
        Sum=Sum+i
    return Sum        

def main():
    Num1=int(input("Please Enter the Number: "))
    Ans=SumOfDigits(Num1)
    print("The Sum of the Digits is ",Ans)


if __name__=="__main__":
    main()