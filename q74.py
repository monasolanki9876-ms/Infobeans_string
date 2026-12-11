'''
Find the longest substring without repeating characters. S = "abcabcbb" "abc"'''


s=input("Enter string:")
longest=""
for i in range(len(s)):
    sub=""
    for j in range(i,len(s)):
       if s[j] not in sub:
          sub+=s[j]
       else:
          break
    if len(sub)>len(longest):
       longest=sub   
print("Longest substring without repeating characters:",longest)        
