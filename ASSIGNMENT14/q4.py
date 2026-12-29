# 4. Write a lambda function which accepts two numbers and returns minimum number.

# 3. Write a lambda function which accepts two numbers and returns maximum number.

MinNum=lambda Num1,Num2:(Num1>Num2)
# MinNum=lambda Num1,Num2:Num1 if (Num1<Num2) else Num2

def main():
    no1=int(input("Please Enter First Number:"))
    no2=int(input("Please Enter Seocnd Number:"))
    Ans=MinNum(no1,no2)
    # print(Ans)
    if Ans==True:
        print("The Minimum Number is :",no1)
    else:
        print("The Minimum Number is :",no2)

if __name__=="__main__":
    main()