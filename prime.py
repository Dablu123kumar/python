
data=int(input("enter any number"))
if data>1:
  for i in range(2,data):
      if data%i==0:
         print(data,"is not prime")
         break
  else:
    print(data,"is prime")
else:
     print(data,"is not prime")