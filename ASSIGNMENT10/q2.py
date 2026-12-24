# 2. Write a program which accepts one number and prints sum of first N natural numbers.

def SumNnumbers(No):
    Total=0
    for i in range(0,No+1,1):
        Total=Total+i
    return Total    

def main():
    Num = int(input("Enter Number : "))
    Result=SumNnumbers(Num)
    print("Sum of N natural numbers",Result)
    
if __name__=="__main__":
    main()




