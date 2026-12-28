# life-stages
my_name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"Hello {my_name.upper()}, you are {age} years old.")
if age <= 15:
    print("You are a child.")
elif age <= 25:
    print("You are a teenager.")
elif age <= 60:
    print("You are an adult.")
else:
    print("You are a senior citizen.")