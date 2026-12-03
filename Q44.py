a = [1, 2, 3]
b = a            # direct assignment (same object)
c = a.copy()     # a real copy
a.append(4)
print("a =", a)
print("b =", b, "<- changes with a (same object)")
print("c =", c, "<- unaffected (separate copy)")
print("a is b:", a is b, "| a is c:", a is c)
