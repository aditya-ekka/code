# LIST

ar = [10, 20, 30, 40]

print(ar[0])
print(ar[-1])
print(ar[1:3])
print(len(ar))

ar.append(50)
print(len(ar))
print(ar[-1])

ar.insert(0, -10)
print(ar[0])
print(ar)

ar.append(10)
while 10 in ar:
   ar.remove(10)
print(ar)

x = ar.pop(3)
print(x)
print(ar)

ar.clear()
print(ar)

ar = [1, 2, 3, 4, 5]
print(ar)
print(ar.index(3)) #

ar.append(2)
ar.append(2)
print(ar.count(2))

ar.sort()
print(ar)

ar.reverse()
print(ar)

ar2 = ar.copy() #shallow copy (data values get duplicated)
print(ar2)

ar2[0] = -1
print(ar)
print(ar2)