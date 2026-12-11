'''
Print list items containing all characters of a given word. 
List = ["apple", "plea"], Word = "pal" "apple", "plea"'''

l=input("Enter string:").split()
word=input("Enter word:")
lst=[]
for i in l:
    found=True
    for ch in word:
        if ch not in i:
            found=False
            break
    if found:
       lst.append(i)
print(lst)        
        

