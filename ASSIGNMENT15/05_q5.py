# 5. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.


from functools import reduce

Maximum=lambda Num1,Num2:Num1 if  Num1>Num2 else Num2 

def main():
    length=int(input("Enter the Length of the list : "))
    data=[]
    for i in range(length):
        num1=int(input("Enter the Numbers to be appended in list : "))
        data.append(num1)
    print(f"Original list is {data}")  

    Ans=reduce(Maximum,data)  
    print(f"The Maximum number in the list is : {Ans}")

if __name__=="__main__":
    main()