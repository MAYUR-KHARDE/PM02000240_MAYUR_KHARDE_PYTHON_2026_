# 8. Write a lambda function which accepts two numbers and returns addition.

Addition = lambda No1,No2:No1+No2

def main():
    num1=int(input("Enter The First Number : "))
    num2=int(input("Enter The Second Number  : "))
    Ans=Addition(num1,num2)
    print(f"Addition is : {Ans}")
    
if __name__=="__main__":
    main()