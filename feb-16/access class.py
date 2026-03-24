#write a code to access class variable using class object
class student:
    name="parveen"
    branch='EEE'
    rollno=229
    percentage=49.8
obj=student()
print("name",obj.name)
print("branch",obj.branch)
print("rollno",obj.rollno)
print("percentage",obj.percentage)