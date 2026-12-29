# 4. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

from functools import reduce

Addition=lambda No1,No2: No1+No2

def main():
    
    length=int(input("Enter the length of the list : "))
    Data=[]
    
    for i in range(length):
        num=int(input("Enter the Number of elements in the list : "))
        Data.append(num)
    print("Original List is ", Data)

    Ans=reduce(Addition,Data)
    print(f"Addition of the list elements is : {Ans}")

if __name__=="__main__":
    main()