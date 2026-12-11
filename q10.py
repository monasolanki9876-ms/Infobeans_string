'''
Trim leading, trailing, or extra spaces.
input: S = "  hello  world  "
output: "hello world"'''

s=input("Enter string:")
rev=s.strip()
r=(" ".join(s.split()))
print(r)