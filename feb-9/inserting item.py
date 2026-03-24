#inserting item() in a desiered location in a dictionary
student={
    "Name":"parveen",
    "Age":29,
    "city":"vijayawada"
}
print("Before Insertion: ",student)
student={
    "Name":student["Name"],
    "Height":6.2,
    "Age":student["Age"],
    "city":student["city"]
}
print(student)
print("order: ",list(student.keys()))