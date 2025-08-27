x=int(input("ENTER  : "))
for i in range(1,x+1):
    for j in range(i):
        print("*",end="")
    for j in range (2*x-2*i):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
    print()
