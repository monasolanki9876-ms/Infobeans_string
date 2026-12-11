'''Create a string from a character array. Char[] = {'h', 'i'} "hi"'''

char=input("Enter Characters:").split()
st=""
for ch in char:
    st+=ch
print(st)    
