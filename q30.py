'''
Replace a word with another word.
 S = "old data", Old="old", New="new" 
 "new data"'''


s=input("Enter string:")
sp=s.split()
old=input("Enter old word:")
new=input("Enter new word:")
print(s.replace(old,new))
