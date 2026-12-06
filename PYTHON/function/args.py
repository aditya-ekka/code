def sum( * args ):
   s = 0
   for i in args:
      s += i
   return s

x = sum(1, 2, 3, 4)
print(x)

