# 1. Write a program which accepts one character and checks whether it is vowel or consonant.

def CheckVowel(Char):
    if Char.lower() in ['a', 'e', 'i', 'o', 'u']:
        return "Vowel"
    else:
        return "Consonant"

def main():
    Char = input("Enter Any Character: ")
    Ans = CheckVowel(Char)
    print(Ans)

if __name__ == "__main__":
    main()