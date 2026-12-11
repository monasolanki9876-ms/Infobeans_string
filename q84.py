'''
Print ASCII value of each character. S = "A" A: 65'''

char=input("Enter characters:").split()
for ch in char:
    print(ch,":",(ord(ch)))
  

