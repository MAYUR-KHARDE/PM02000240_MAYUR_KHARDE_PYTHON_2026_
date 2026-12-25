# 5. Write a program which accepts one number and checks whether it is palindrome or not.

def Pallindrome(Num):
    reverse_lst=[]
    NUM_lst=[int(x) for x in str(Num)]
    for i in range(len(NUM_lst)-1,-1,-1):
        reverse_lst.append(NUM_lst[i])
    reverse_lst_str = "".join(map(str, reverse_lst))
    
    if reverse_lst_str==str(Num):
        return True
    else:
        return False

def main():
    num1=int(input("Enter Any Number : "))
    Ans=Pallindrome(num1)
    if Ans==True:
        print("Number is pallindrome")
    else:
        print("Number is not a pallindrome")    

if __name__=="__main__":
    main()