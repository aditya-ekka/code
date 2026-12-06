# immutable
# uses less mem than list

t = (1, 2, 3, 4, 5, 2)
print(t)

print(t[0:len(t):2])

print(t.count(2))
print(t.index(5))

a = (1)
b = (1,) #single element tuple

print(a)
print(b)

print(type(a))
print(type(b))