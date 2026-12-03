t = (10, 20, 30)
try:
    t[1] = 99
except TypeError as e:
    print("Error:", e)
t = t[:1] + (99,) + t[2:]
print("Modified tuple:", t)
