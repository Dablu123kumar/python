def TOH(num,start,aux,end):
    if num==1:
        print ("move disk 1 from disk",start,"to destination",end)
        return
    TOH(num-1,start,end,aux)
    print("move disk{} from rod {} to rod {}".format(num,start,end))
    TOH(num-1,aux,start,end)
       
num = int(input("enter number of disck"))
TOH(num,"A","B","C")