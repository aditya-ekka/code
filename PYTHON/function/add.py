def add(a, b): # parameter
   return a + b 

x = add(2, 3) # argument
print(x)


# POSITIONAL ARGUMENTS

def display(name, age):
   print(name, str(age) + '10')

display("Adie", "Ekka")
display("adie", 20)


# KEYWORD ARGUMENTS

display(name="Aditya Ekka", age=20)
display(age = 22, name = "Rahul Maravi")

# DEFAULT ARGUMENTS

def display2 (name = "Ram", age = 30):
   print(name, age)

display2(19) #this is wrong
display2(age=19)

