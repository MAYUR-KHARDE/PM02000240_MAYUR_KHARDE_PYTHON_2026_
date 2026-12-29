# 10. Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.


CheckEven=lambda num1:num1%2==0

def main():
    length=int(input("Enter the length of list : "))
    data=[]

    for i in range(1,length,1):
        num1=int(input("Enter the numbers to be appended in the list : "))
        data.append(num1)

    print(f"original list is {data}")
    
    ans=list(filter(CheckEven,data))
    print("Transformed list is ",ans)
    print("Count of even is  ",len(ans))

if __name__=="__main__":
    main()