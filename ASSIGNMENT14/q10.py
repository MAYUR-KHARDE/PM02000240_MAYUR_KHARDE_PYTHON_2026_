
# 10. Write a lambda function which accepts three numbers and returns largest number.

# def LargestNum(num1,num2,num3):
#     Largest=0
#     if (num1>num2>num3):
#         largest=num1
#     elif (num2>num1>num3):
#         largest=num2
#     else:
#         largest=num3
#     return largest     
#        
LargestNum=lambda num1,num2,num3:num1 if (num1>num2 and num1>num3) else(num2 if num2>num1 and num2>num3 else num3)
def main():
    Num1=int(input("Please Enter First Number : "))
    Num2=int(input("Please Enter Second Number : "))
    Num3=int(input("Please Enter Third Number : "))
    Ans=LargestNum(Num1,Num2,Num3)
    print(f"Largest number is : {Ans}")
if __name__=="__main__":
    main()