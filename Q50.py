a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7}
print("Set A:", a)
print("Set B:", b)
print("Union                :", a | b, "or", a.union(b))
print("Intersection         :", a & b, "or", a.intersection(b))
print("Difference (A - B)   :", a - b, "or", a.difference(b))
print("Symmetric difference :", a ^ b, "or", a.symmetric_difference(b))
