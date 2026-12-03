lst = [11, 22, 33, 44, 55, 66, 77, 88]
even = odd = 0
for n in lst:
    if n % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even elements:", even)
print("Odd elements :", odd)
