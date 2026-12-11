'''
Print all substrings of length n. S = "abc", n = 2 "ab, bc"'''


s=input("Enter string:")
n=int(input("Enter length of substrings:"))
for i in range(len(s)-n+1):
    print(s[i:i+n],end=" ")
