# 4. Write a program which accepts one number and prints all even numbers till that number.

# lst =[1,2,3,4,5]
# print(*lst)


def EvenPrint(Num): 
    lst=[]
    for i in range(Num,1,-1):
        if(i%2==0):
            lst.append(i)
    return lst        

def main():
    Num=int(input("Please Enter A number : "))
    Ans=EvenPrint(Num)
    print(f"Prints all even numbers till {Num} are: {','.join(map(str, Ans))}")

if __name__=="__main__":
    main()