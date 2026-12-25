# 1. Write a program which accepts one number and checks whether it is prime or not.

def CheckPrime(No):
    if No <= 1 :
        return False
    for i in range(2,No):
        if No%2==0:
            return False
    return True    

def main():
    Num1=int(input("Enter Any Number : "))
    Result=CheckPrime(Num1)
    if Result==True:
        print("The Entered Number is PriMe")
    else:
        print("The Entered Number is NOT PriMe")

if __name__=="__main__":
    main()