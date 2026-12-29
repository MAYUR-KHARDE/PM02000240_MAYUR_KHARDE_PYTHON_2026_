# 6. Write a lambda function which accepts one number and returns True if number is odd otherwise False.

CheckOdd=lambda No:(No%2==1)

def main():
    num1=int(input("Please Enter A Number : "))
    Ans=CheckOdd(num1)
    print(Ans)

if __name__=="__main__":
    main()
