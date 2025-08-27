n=int(input("ENTER : "))
for i in range(n,0,-1):
    print("*",end="")
    for j in range(n+1-i):
        print("_",end="")
    print("*",end="")
    print()
