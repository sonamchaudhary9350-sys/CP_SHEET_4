n=int(input("enter the no : "))
for i in range(n):
    for j in range(2):
        print("*",end=" ")
    if i==0 or i==n-1:
        for j in range(n-2):
            print("*",end=" ")
    print()