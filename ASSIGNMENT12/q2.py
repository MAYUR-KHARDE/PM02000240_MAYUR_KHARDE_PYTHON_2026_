# 2. Write a program which accepts one number and prints its factors.

def Factors(Num):
    factor_lst = []
    for i in range(1, Num + 1):
        if Num % i == 0:
            factor_lst.append(i)
    return factor_lst


def main():
    Num1 = int(input("Enter Any Number: "))
    Ans = Factors(Num1)
    print("Factors are:", Ans)


if __name__ == "__main__":
    main()