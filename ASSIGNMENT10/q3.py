# 3. Write a program which accepts one number and prints factorial of that number.

def Factorial(Num):
    result=1
    if Num==0:
        result=1
    else:
        for i in range(Num,0,-1):
            result=result*i
    return result        

def main():
    Num=int(input("Please Enter A number : "))
    Ans=Factorial(Num)
    print("Factorial of the nUmber is : ",Ans)

if __name__=="__main__":
    main()