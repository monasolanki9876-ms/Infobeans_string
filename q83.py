'''
Create a string from a byte array. Byte[] = {72, 101, 108} (ASCII for H, e, l) "Hel"'''

byte=list(map(int,input("Enter byte values:").split()))
asci=""
for i in byte:
    asci+=chr(i)
print(asci)    