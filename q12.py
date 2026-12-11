'''
Get the Unicode code point of a character at index. 
Input: S = "A", Index = 0
Output:  65'''


s=input("Enter string:")
index=int(input("Enter index :"))
value=ord(s[index])
print("The value is:",value)