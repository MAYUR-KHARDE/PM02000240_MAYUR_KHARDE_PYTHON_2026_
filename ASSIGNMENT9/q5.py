# 5. Write a program which accepts one number and checks whether it is divisible by 3 and 5
# DivisibleCheck=lambda No1:No1%3==0 and No1%5==0

def DivisibleCheck(No1):
    return  No1%3==0 and No1%5==0
    # if No1%3==0 and No1%5==0:
    #     return True
    # else:
    #     return False
    

def main():
    Num=int(input("Enter Any Number : "))
    Ans=DivisibleCheck(Num)
    if Ans==True:
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")

if __name__=="__main__":
    main()