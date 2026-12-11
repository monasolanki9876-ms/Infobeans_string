'''
Check if a substring appears at both the start and end. 
S = "abcabca", Sub="abca"
 TRUE'''


s=input("Enter string:")
sub=input("Enter substring:")
if s.startswith(sub) and s.endswith(sub):
    print("TRUE")
else:
    print("FALSE")    