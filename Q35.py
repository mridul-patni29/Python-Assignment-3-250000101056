lst = [45, 12, 89, 34, 7]
print("Original  :", lst)
print("Ascending :", sorted(lst))
print("Descending:", sorted(lst, reverse=True))
lst.sort()
print("After lst.sort():", lst)
lst.sort(reverse=True)
print("After lst.sort(reverse=True):", lst)
