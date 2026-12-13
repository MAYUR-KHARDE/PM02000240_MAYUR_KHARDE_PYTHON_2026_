# 9. Write a program to take user's name and age and display:
# Hello <name>, you will turn <age+1> next year.


name=input("Enter your name:")
age=int(input("Enter your age:"))
# print(f"Hello {name}, you will turn {age+1} next year.")
print("Hello", name+",", "you will turn", age+1, "next year.")


# Output
# $ python q9.py 
# Enter your name:Mayur
# Enter your age:34
# Hello Mayur, you will turn 35 next year.