'''
Check if two strings are anagrams. S1 = "listen", S2 = "silent" TRUE'''

s1=input("Enter string 1:")
s2=input("Enter string 2:")
if sorted(s1)==sorted(s2):
    print("TRUE")
else:
    print("FALSE")    