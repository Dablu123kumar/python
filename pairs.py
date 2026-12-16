def makePairs(list1,list2):
    result=[]
    for i in range (len(list1)):
        result.append((list1[i],list2[i]))
    return result
print(makePairs([1,2,3,4],[5,6,7,8]))
print(makePairs( [],[]))    