n=int(input("enter the no : "))
a=n*2
for i in range(n):
    for j in range(a):
        print("*",end=" ")
    print()
    a -= 2
print("*")