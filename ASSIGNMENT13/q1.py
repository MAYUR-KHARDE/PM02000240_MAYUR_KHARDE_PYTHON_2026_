# 1. Write a program which accepts length and width of rectangle and prints area.
def AreaOfRectangle(Length, Width):
    Area = Length * Width
    return Area


def main():
    Length = float(input("Enter Length: "))
    Width = float(input("Enter Width: "))

    Ans = AreaOfRectangle(Length, Width)

    print("Area of Rectangle:", Ans)


if __name__ == "__main__":
    main()