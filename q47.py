'''
Check for substring using concatenation trick. 
S1="CDAB", S2="ABCD" True (S1 is in S2+S2)'''


s1=input("Enter string1:")
s2=input("Enter string2:")
if s1 in (s2+s2):
    print("True")
else:
    print("False")    