#updating a exisiting value and the value check deleting also
student={
    "name":"Parveen",
    "age":30,
    "weight":72,
    "height":6.4
}
print(student)
student["age"]=52
print(student)
print("name" in student)
print("Height" in student)
del student["age"]
print(student)
print("length:",len(student))
print("only keys",student.keys())
print("only values",student.values())

