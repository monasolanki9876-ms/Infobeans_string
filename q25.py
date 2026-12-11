'''
Count total words in a string.
 S = "This is a test"
   4'''

s=input("Enter string:")
new=s.split()
print("Count total words in a string:",len(new))


s=input("Enter string:")
count=0
sp=s.split()
for i in range(len(sp)):
    count+=1
print("Total no. of words in a string:",count)