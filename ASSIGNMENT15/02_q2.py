
# 2. Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.


CheckEven=lambda Num:Num%2==0

def main():
    
    Data=[]
    length=int(input("Enter the length of the list : "))
    
    for i in range(length):
        num=int(input("Enter the number : "))
        Data.append(num)
    print("Your Original List is ",Data)

    TransformEven=list(filter(CheckEven,Data))
    print("Your transformed filtered List Of Even Numbers is  : ",TransformEven)

if __name__=="__main__":
    main()

