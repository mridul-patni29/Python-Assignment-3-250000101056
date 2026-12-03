lst = [1, 2, 3]
lst.append(4)
print("After append(4)       :", lst)
lst.append([5, 6])
print("After append([5, 6])  :", lst)
lst = [1, 2, 3]
lst.extend([5, 6])
print("After extend([5, 6])  :", lst)
lst.insert(1, 99)
print("After insert(1, 99)   :", lst)
