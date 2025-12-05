n=int(input("enter the no : "))
for i in range(n,1,-1):
    for j in range(i):
        print("*", end=" ")
    print()