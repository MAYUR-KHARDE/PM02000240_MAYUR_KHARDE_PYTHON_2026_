# 7. Write a lambda function which accepts one number and returns True if divisible by 5.

DivisibleBy5=lambda num1: num1%5==0

def main():
    num1=int(input("Please Enter A Number : "))
    Ans=DivisibleBy5(num1)
    print(f'Is the number divisible by 5 True or False? : {Ans}')

if __name__=="__main__":
    main()