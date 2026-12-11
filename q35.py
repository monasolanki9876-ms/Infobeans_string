'''
Find the first palindrome word. 
S = "this madam is here" 
"madam"'''

s=input("Enter string:")
sp=s.split()
for i in sp:
    if i==i[ : :-1]:
        print("First Palindrome word:",i)
        break