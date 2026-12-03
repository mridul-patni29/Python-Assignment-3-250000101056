s = input("Enter a string: ")
t = s.lower()
rev = ""
for ch in t:
    rev = ch + rev
if t == rev:
    print(s, "is a palindrome")
else:
    print(s, "is not a palindrome")
