# 4. Write a program which accepts one number and prints reverse of that number.

def Reverse(Num):
    reverse_lst=[]
    NUM_lst=[int(x) for x in str(Num)]
    for i in range(len(NUM_lst)-1,-1,-1):
        reverse_lst.append(NUM_lst[i])
    reverse_lst_str = "".join(map(str, reverse_lst))
    return reverse_lst_str

def main():
    num1=int(input("Enter Any Number : "))
    Ans=Reverse(num1)
    print(Ans)

if __name__=="__main__":
    main()