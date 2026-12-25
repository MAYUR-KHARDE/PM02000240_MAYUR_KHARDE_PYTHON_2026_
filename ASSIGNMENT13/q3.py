# 3. Write a program which accepts one number and checks whether it is perfect number or not.

def CheckPerfect(Num):
    Sum = 0
    for i in range(1, Num):
        if Num % i == 0:
            Sum = Sum + i

    if Sum == Num:
        return "Perfect Number"
    else:
        return "Not a Perfect Number"

def main():
    Num1 = int(input("Enter Any Number: "))
    Ans = CheckPerfect(Num1)
    print(Ans)

if __name__ == "__main__":
    main()