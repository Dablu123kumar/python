# take float number only
def is_float(num):
    try:
        float(num)
        return True
    except Exception:
        return False
def get_float(msg):
    while True:
        num = input(msg)
        if is_float(num)==True and not num.isdecimal():
            num=float(num)
            return num
        else:
            print("enter only float value ")
x=get_float("enter only float value")
print(x)