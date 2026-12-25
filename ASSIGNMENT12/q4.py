# 4. Write a program which accepts one number and prints that many numbers starting from 1.

def PrintNumbers(Num):
    for i in range(1, Num + 1,1):
        print(i)


def main():
    Num1 = int(input("Enter Any Number: "))
    PrintNumbers(Num1)


if __name__ == "__main__":
    main()