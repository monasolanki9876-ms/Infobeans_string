'''
Find the first occurrence of a word.
 S = "Test this test", Word = "test"
    10 (index)'''
s=input("Enter string:")
word=input("Enter word:")
count=0
i=0
while i<=len(s)-len(word):
    j=0
    match=1
    while j<len(word):
        if s[i+j]!=word[j]:
            match=0
            break
        j+=1
    if match ==1:
        count+=1
    i+=1        




            





            

              
              
              
