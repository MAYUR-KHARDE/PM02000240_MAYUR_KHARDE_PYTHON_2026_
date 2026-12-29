# 3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

checkOdd=lambda Num: Num%2==1

def main():
    Data=[]
    length=int(input("Enter the lentgh of list : "))

    for i in range(length):
        num=int(input("Enter the numbers of the list : "))
        Data.append(num)

    print("The oRiginal List Entered is : ", Data)
    
    FilterOddList=list(filter(checkOdd,Data))
    print(f"the Transformed filtered off list is {FilterOddList}")


if __name__=="__main__":
    main()