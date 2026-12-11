'''
Divide a string into n equal parts. S = "abcdef", n = 3 "ab", "cd", "ef"'''

s=input("Enter string:")
n=int(input("Enter n:"))
p=(len(s)//n)
for i in range(0,len(s),p):
    print(s[i:i+p],end=",")


