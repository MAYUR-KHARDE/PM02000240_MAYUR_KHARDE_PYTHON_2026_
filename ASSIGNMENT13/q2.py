# 2. Write a program which accepts radius of circle and prints area of circle.

def AreaOfCircle(Radius):
    Area = 3.14 * Radius * Radius
    return Area

def main():
    Radius = float(input("Enter Radius: "))
    Ans = AreaOfCircle(Radius)
    print("Area of Circle:", Ans)


if __name__ == "__main__":
    main()