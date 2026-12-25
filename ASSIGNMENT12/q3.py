# 3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.
def ArithmeticOperations(Num1, Num2):
    Add = Num1 + Num2
    Sub = Num1 - Num2
    Mul = Num1 * Num2
    Div = Num1 / Num2

    return Add, Sub, Mul, Div

def main():
    Num1 = int(input("Enter First Number: "))
    Num2 = int(input("Enter Second Number: "))

    Add, Sub, Mul, Div = ArithmeticOperations(Num1, Num2)

    print("Addition:", Add)
    print("Subtraction:", Sub)
    print("Multiplication:", Mul)
    print("Division:", Div)

if __name__ == "__main__":
    main()