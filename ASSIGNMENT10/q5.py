# 5.Write a program which accepts one number and prints all odd numbers till that number.




def OddPrint(Num): 
    lst=[]
    for i in range(Num,0,-1):
        if(i%2==1):
            lst.append(i)
    return lst        

def main():
    Num=int(input("Please Enter A number : "))
    Ans=OddPrint(Num)
    print(f"Prints all ODD numbers till {Num} are: {','.join(map(str, Ans))}")

if __name__=="__main__":
    main()