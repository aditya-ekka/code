student = {
   "name" : "Aditya Ekka",
   "age" : 20,
   "branch" : "CSE"
}

print(type(student))
print(student)

print(student["name"])
print(student["age"])

print(type(student["age"]))
print(type(2))

print(student.get("age")) #retrieves value safely

print(student.keys())
print(student.values())
print(student.items())

print(type(student.keys()))
print(type(student.values()))
print(type(student.items()))


print()

for i in student.keys() :
   print (i)
print()

for i in student.values() :
   print (i)
print()

for i in student.items() :
   print (i)
print()


student.pop("name")
print(student)

student.popitem() #remove last inserted item
print(student)

# set default
# update

student.clear()
print(student)