a = [1, 2, 3]
b = [4, 5, 6]
print("Using + :", a + b)
c = a.copy()
c.extend(b)
print("Using extend():", c)
print("Using unpacking:", [*a, *b])
