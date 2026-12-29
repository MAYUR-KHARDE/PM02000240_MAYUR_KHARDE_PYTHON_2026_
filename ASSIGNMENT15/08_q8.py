# 8. Write a lambda function using filter() which accepts a list of numbers and
#  returns a list of numbers divisible by both 3 and 5.

CheckDivisible=lambda num1:num1%3==0 and num1%5==0 

def main():
    length=int(input("Enter length of the List : "))
    data=[]
    for i in range(length):
        num1=int(input("Enter the number you want to append : "))
        data.append(num1)
        
    print(f"the Original list is : {data}")
    tranformedData=list(filter(CheckDivisible,data))
    print(f"the transformed list is : {tranformedData}")
        
if __name__=="__main__":
    main()