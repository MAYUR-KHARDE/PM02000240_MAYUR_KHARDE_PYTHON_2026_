#4. Write a program which accepts one number and prints binary equivalent.

def Binary(Num):
    return bin(Num)[2:]


def main():
    Num1 = int(input("Enter Any Number: "))

    Ans = Binary(Num1)

    print("Binary Equivalent:", Ans)


if __name__ == "__main__":
    main()