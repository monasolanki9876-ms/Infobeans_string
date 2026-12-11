'''
Count total alphabets, digits, and special characters. 
S = "a1b!c2" 
Alphabets: 3, Digits: 2, Special: 1'''


s=input("Enter string:")
alpha=0
digit=0
special=0
for i in range(len(s)):
    if s[i].isalpha():
        alpha+=1
    elif s[i].isdigit():
        digit+=1
    elif s[i]!=" ":
        special+=1
print("Alphabets:",alpha,"Digits:",digit,"Special Character:",special)        


