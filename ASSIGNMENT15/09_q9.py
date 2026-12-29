# 9. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce

Product=lambda num1,num2:num1*num2

def main():
    length=int(input("Enter the length of the list : "))
    Data=[]
    for i in range(length):
        num1=int(input("Enter the numbers to be appended in list : "))
        Data.append(num1)
    print("The Original List is ",Data)
    ans=reduce(Product,Data)
    print("The Product of the list is : ",ans)
    
if __name__=="__main__":
    main()