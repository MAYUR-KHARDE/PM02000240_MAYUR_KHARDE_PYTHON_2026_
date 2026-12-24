# 3. Write a program which accepts one number and prints square of that number.
# Square=lambda No:No*No

def Square(No):
    return No*No

def main():
    Num1=int(input("Please Enter a Number : "))
    Ans=Square(Num1)
    print("Square of the number is ",Ans)
    
if __name__=="__main__":
    main()