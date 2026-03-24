#creating some data of a student and print it
student={"Name":"parveen",
         "roll.no":229,
         "Branch":"BE-EEE",
         "Percentage":49.8
        }
print(student)
print(student["Name"])
#print(student["Phone"])
#get() method is used to get the value of a key in a dictionary.It 
print(student.get("Name"))
#print(student.get("Phone"))
print(student.get("Phone","phone number key not found"))
