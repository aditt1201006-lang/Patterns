n=int(input("ENTER : "))
for i in range(1,n+1):
    for j in range(1,n):
        if j==1 or j==n:
            print("*",end="")
        print("_",end="")
    print()
