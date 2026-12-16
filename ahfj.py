def func(s):

        if len(s) <= 1:
            return s

        return func(s[ 2 : ]) + s[0]
print( func( "AeI123" ) )   
