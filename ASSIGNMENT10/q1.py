# 1. Write a program which accepts one number and prints multiplication table of that number.

def MultiplicationTable(No):
    for i in range(1,11,1):
        print( No * i)


def main():
    
    Num = int(input("Enter Number : "))
    MultiplicationTable(Num)

    
if __name__=="__main__":
    main()




