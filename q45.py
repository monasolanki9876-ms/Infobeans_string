'''
Check whether a string starts with or ends with another string.
 S = "apple pie", Prefix = "apple", Suffix = "pie" 
 Start: True, End: True'''

s=input("Enter string:")
prefix=input("Enter prefix:")
suffix=input("Enter suffix:")
sp=s.split()
if sp[0]==prefix and sp[-1]==suffix:
    print("Start: True, End: True")
elif sp[0]==prefix and sp[-1]!=suffix:
    print("Start: True, End: False") 
elif sp[0]!=prefix and sp[-1]==suffix:
    print("Start: False, End: True")
elif sp[0]!=prefix and sp[-1]!=suffix:
    print("Start: False, End: False")        
