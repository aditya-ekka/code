# unordered collection of unique elements

s = {1, 2, 3, 4, 2, 2}

print(s)

s.add(5)
print(s)

#s.update() uses iterable 

s.remove(2) # error if absent
print(s)

s.discard(2) # no err if absent
print(s)


s.pop() # removes random element
print(s)

s.clear()
print(s)