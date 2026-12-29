# 5. Write a program which accepts marks and displays grade.
# Condition Example:
# ≥75
# Distinction
# 260 First Class
# 50 Second Class
# <50-Fail

def CalculateGrade(Marks):
    if Marks >= 75:
        return "Distinction"
    elif Marks >= 60:
        return "First Class"
    elif Marks >= 50:
        return "Second Class"
    else:
        return "Fail"

def main():
    Marks = float(input("Enter Your Marks: "))
    Ans = CalculateGrade(Marks)
    print("Your Grade:", Ans)

if __name__ == "__main__":
    main()