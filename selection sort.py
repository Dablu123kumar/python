x=[12,24,20,30,14,11,25,98,74,65,35,]
for i in range(0,len(x)-1):
    for j in range (i+1,len(x)):
        if x[i]>x[j]:
            c=x[j]
            x[j]=x[i]
            x[i]=c
print(x)