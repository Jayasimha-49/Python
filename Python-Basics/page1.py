my_name=input("What is your name? ")
my_age=int(input("How old are you? "))
print("My Name is",my_name.upper()) 
print("I am",my_age,"years old.")
print("Tables of my age is ")
for i in range(1,11):
    print(my_age,"x",i,"=",my_age*i)