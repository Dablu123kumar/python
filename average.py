def computeAverage(numbers):
   try:
      return sum(numbers)/len(numbers)
   except ZeroDivisionError:
      return 0
numbers =[1,2,3,4,6,5,7,9,8]
print(computeAverage(numbers))
numbers=[]
print(computeAverage(numbers))

    