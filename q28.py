'''
Count occurrences of a word. 
S = "word word other word", 
Word = "word" 3'''


s=input("Enter string:")
word=input("Enter word:")
sp=s.split()
count=0
for i in sp:
    if i==word:
       count+=1           
print("Count of word:",count)