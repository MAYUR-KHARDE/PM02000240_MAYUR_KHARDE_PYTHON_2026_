# 4. Write a program which accepts one number and prints cube of that number.

# Cube=lambda No:No*No*No

def Cube(No):
    return No*No*No

def main():
    Num1=int(input("Please Enter A Number : "))
    Ans=Cube(Num1)
    print("Cube of the number is ",Ans)
    
if __name__=="__main__":
    main()