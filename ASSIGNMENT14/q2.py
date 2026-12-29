# 2. Write a lambda function which accepts one number and returns cube of that number.

Cube=lambda Num:Num**3

def main():
    num=int(input("Enter A Number : "))
    Ans=Cube(num)
    print("The cube of the number is : ",Ans)

if __name__=="__main__":
    main()