# 6. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.

from functools import reduce

CheckMin=lambda Num1,Num2 : Num1 if Num1<Num2 else Num2

def main():
    length=int(input("Enter the length of the list : "))
    data=[]
    for i in range(length):
        num1=int(input("Enter The numbers to be appended in list : "))
        data.append(num1)
    print("Original list is : ",data)
    ans=reduce(CheckMin,data)
    print(f"the minimum number in the list is : {ans}")
    

if __name__=="__main__":
    main()