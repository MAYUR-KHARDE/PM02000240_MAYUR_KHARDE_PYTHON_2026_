# 2. Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.

# CheckGreater = lambda num1, num2: num1 if num1 > num2 else num2 if num1 < num2 else None

def CheckGreater(num1, num2):
    greaterNumber = 0
    if num1 > num2:
        greaterNumber = num1
    elif num1 < num2:
        greaterNumber = num2
    else:
        return None

    return greaterNumber


def main():
    No1 = int(input("Enter the First Number: "))
    No2 = int(input("Enter the Second Number: "))

    Ans = CheckGreater(No1, No2)

    if Ans is None:
        print("Both Numbers are equal")
    else:
        print("Greater Number is:", Ans)    


if __name__ == "__main__":
    main()