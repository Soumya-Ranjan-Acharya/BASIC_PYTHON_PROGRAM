n=int(input("Enter n:"))
for i in range(3,n):
    for j in range(2,i):
        if(i%j==0) or (i+1)%2==0:
            break
        else:
            if i+2 <= n:
                print(i,i+2)