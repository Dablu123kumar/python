list = [1,2,3,4,5,6,7,8,9]
def rprint(list):
    if len(list)==0:
        return ""
    else:
        print(list[-1],end="")
        rprint(list[:-1])