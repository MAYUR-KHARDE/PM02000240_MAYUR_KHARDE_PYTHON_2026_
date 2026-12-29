# 9. Write a lambda function which accepts two numbers and returns multiplication.


Multiplication = lambda no1,no2:no1*no2

def main():
    Num1=int(input("Enter First Number : "))
    Num2=int(input("Enter Second Number : "))
    Ans=Multiplication(Num1,Num2)
    print(f"Multiplication of the Numbers is : {Ans}")
if __name__=="__main__":
    main()