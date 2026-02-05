a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}
a.remove(3)
print("after remove:", a)
a.discard(10)
print("after discard:", a)
a.add(10)
print("after add:", a)
print("union:", a.union(b))
print("intersection:", a.intersection(b))
print("difference (a-b):", a.difference(b))
print("symmetric difference:", a.symmetric_difference(b))
