# random password gemerator 
import random
import string 
# randomNumber = random.choice([2,4,5])
# print(randomNumber)
# print(string.ascii_letters)
# print(string.digits)
# print(string.punctuation)
pass_len = 12
charValue = string.ascii_letters+string.digits+string.punctuation
# method 1 
# password = ''
# for i in range(pass_len):
#     password += random.choice(charValue)

# method 2 
password = "".join([random.choice(charValue) for i in range(pass_len)])
print(f'your password is {password}')