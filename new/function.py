# function 


# def hello():
#     print('hello world')

# hello()

# def add(a,b):
#     print('sum is:',a+b)

# add(2,8)
# add(5,4)
# add(46,19)

# types of arguments



def palindrome(st):
    rev = ''
    for i in range(len(st)-1,-1,-1):
        rev += st[i]
    if rev == st:
        return (f'{st} is a palindrome')
    else:
        return (f'{st} is not a palindrome')
print(palindrome('madam'))
print(palindrome('hello'))