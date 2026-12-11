'''
Find the longest common prefix among strings. Strings = ["flower", "flow", "flight"] "fl'''

s = input("Enter strings: ").split()
word=s[0]
ans=""
i=0
for ch in word:
	found=True
	for name in s:
		if i>=len(name) or name[i]!=ch:
			found=False
			break
	i+=1
	if found:
		ans+=ch
	else:
		break
print("answer: ",ans)

          
        