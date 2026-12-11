'''Count how many times 'life' appears in a string. S = "life is life" 2
'''


s=input("Enter string:")
sp=s.split()
count=0
for i in range(len(sp)):
    if sp[i]=='life':
        count+=1
print("life appears in a string :",count,"times")        