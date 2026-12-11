'''
Find the longest palindromic substring. S = "babad" "bab" (or "aba")'''

s = input("Enter string: ")
longest = ""

for i in range(len(s)):
    for j in range(i, len(s)):
        sub = s[i:j+1]       
        if sub == sub[::-1]:
            if len(sub) > len(longest):
                longest = sub

print("Longest Palindromic Substring:", longest)