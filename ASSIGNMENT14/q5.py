# 5. Write a lambda function which accepts one number and 
# returns True if number is even otherwise False.

CheckEven=lambda No:(No%2==0)

def main():
    num1=int(input("Please Enter A Number : "))
    Ans=CheckEven(num1)
    print(Ans)

if __name__=="__main__":
    main()
