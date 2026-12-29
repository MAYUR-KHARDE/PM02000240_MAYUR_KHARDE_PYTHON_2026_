# 7. Write a lambda function using filter() which accepts a list of strings and 
# returns a list of strings having length greater than 5.


checkLength=lambda word:len(word)>5

def main():
    length=int(input("Enter the length of the list : "))
    data=[]
    for i in range(length):
        words=input("Enter the words to be input in list : ")
        data.append(words)
    print(f"Orginal list is : {data}")
    
    TransformedList=list(filter(checkLength,data))
    print(f"The Transformed filtered list is : {TransformedList}")

if __name__=="__main__":
    main()