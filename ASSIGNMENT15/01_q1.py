# 1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.


Square=lambda Num:Num**2;

def main():
    List=[]
    length=int(input("Enter the length of the list Which you Want: "))
    
    for i in range(length):
        num=int(input("Numbers to be Appended : "))
        List.append(num)
    print("Input List is : ",List)    

    ListSquare=list(map(Square,List))
    
    print("Transformed List is (Square of each elements in List): ",ListSquare)


if __name__=="__main__":
    main()