a = 5
# try:
#     print(9/a)
# except ZeroDivisionError:
#     print('Sorry , you cannot devide by zero')

# print('execution continues')

# try:
#     print(9/a)
# except Exception as error:
#     print('Sorry ,  the error is ', error)
# else:
#     print('no error occured')
# finally:
#     print('this will always execute')

# print('execution continues')


# custome error handling 
try:
    if a<5:
        raise ValueError('value must be atleast 5 or above')
    else:
        print('value is accepted')
except Exception as error:
    print('error is ', error)

print('execution continues')