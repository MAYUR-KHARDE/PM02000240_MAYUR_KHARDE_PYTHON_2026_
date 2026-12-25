# 5. Write a program which accepts one number and prints that many numbers in reverse order.

def PrintReverse(Num):
    for i in range(Num, 0, -1):
        print(i, end="")


def main():
    Num1 = int(input("Enter Any Number: "))
    PrintReverse(Num1)


if __name__ == "__main__":
    main()