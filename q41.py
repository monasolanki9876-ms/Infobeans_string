'''
Check if a string contains a substring (without using contains()). S1 = "Hello", Sub = "ell" TRUE'''


s=input("Enter string:")
sub=input("Enter substring:")
if sub in s:
    print("TRUE")
else:
    print("FALSE")    