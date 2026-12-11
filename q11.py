'''
Get the character at a given index.
 S = "Python", Index = 2    t'''
'''
s=input("Enter string:")
index=int(input("Enter index :"))
value=s[index]
print("The value is:",value)'''


s=input("Enter string:")
index=int(input("Enter index:"))
for i in range(len(s)):
    if i==index:
        print("The value is :",s[i])