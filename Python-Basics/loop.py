# For loop and While loop in Python
i=int(input("Enter starting tables number:"))
j=int(input("Enter ending tables number:"))
for i in range(i,j+1):
    print(f"Table of {i}:")
    k=1
    while k<=10:
        print(f"{i} x {k} = {i*k}")
        k+=1