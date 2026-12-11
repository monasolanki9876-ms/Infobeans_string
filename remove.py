n=input("Enter:")
total=""
i=0
while i<len(n):
    ch=n[i]
    if ch>='a' and ch<='z' or ch>='A' and ch<='Z' or ch>='0' and ch<='9' or ch==" ":
        total+=ch
        if ch in "!@#$%&^&*~`":
          continue
    i+=1
print("Output:",total)        