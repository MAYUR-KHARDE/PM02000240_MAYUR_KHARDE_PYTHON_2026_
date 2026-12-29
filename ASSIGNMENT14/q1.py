
# 1. Write a lambda function which accepts one number and returns square of that number.


Square=lambda Num:Num**2

def main():
    no1=int(input("Please enter one number : "))
    ans=Square(no1)
    print("Square of the number is :",ans)

if __name__=="__main__":
    main()