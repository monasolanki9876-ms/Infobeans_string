name=input("Enter student name:").lower()
count=0
vowel="aeiou"
for i in name:
    if i not in vowel:
        count+=1
    if i==" ":
        count-=1    
print("Total Consonants:",count)        
