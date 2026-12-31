# Logical operators

name=input("Enter student name: ")
marks=int(input("Enter marks: "))
attendance=int(input("Enter attendance percentage: "))
                                                       
print("Student Name:",name)
print("Student Marks:",marks)
print("Attendance Percentage:",attendance)
                                          
if(marks>=18 and attendance>75):
    print(name,"is Eligible")
elif(marks>=18 and attendance>=50 and not attendance>75):
    print(name, "is Eligible with Attendance Fine")
elif(marks<18 or attendance<50):
    print(name, "is Not Eligible")
else:
    print(name, "is Not Eligible")
                                                  
'''This program demonstrates the use of logical operators (and, or, not) in Python.
It determine student eligibility based on marks and attendance percentage.'''
