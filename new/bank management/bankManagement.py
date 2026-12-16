import json
import random
import string
from pathlib import Path

class Bank:
     database = 'data.json'
     data = []
     try:
          if Path(database).exists():
               with open(database) as fs:
                    data = json.loads(fs.read())
          else:
               print('no such file exists')

     except Exception as error:
          print(f'Error is {error}')

     @staticmethod
     def __updateDetails():
          with open(Bank.database,'w') as fs:
              fs.write(json.dumps(Bank.data)) 
     
     @classmethod
     def __accountgenerate(cls):
          alpha = random.choices(string.ascii_letters,k=3)
          num = random.choices(string.digits, k = 3)
          spachar = random.choices(string.punctuation,k=1)
          id = alpha+num+spachar
          random.shuffle(id)
          return "".join(id)

     def createAccount(self):
          info = {
               'name': input('enter your name'),
               'age':int(input('enter your age')),
               'email':input('enter your email'),
               'pin':int(input('enter your 4 no. pin ')),
               'accountNo':Bank.__accountgenerate(),
               'balance':0,
          }
          if info['age'] < 18 or len(str(info['pin'])) < 4:
               print('sorry you cannot create your account')
          else:
               print('account has been created successfully')
               for i in info:
                    print(f'{i} : {info[i]}')
               print('please note down your account number')
               Bank.data.append(info)
               Bank.__updateDetails()
     
     def depositMoney(self):
          accnumber = input('enter your account number')
          pin = int(input('enter your 4 digit pin'))
          # print(Bank.data)
          userData = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin ]
          if userData == False:
               print('sorry no data found')
          else:
               amount = int(input('enter amount to deposit'))
               if amount >10000 or amount< 0:
                    print('sory , you can deposit amount between 0 to 10000')
               else:
                    print(userData[0])
                    userData[0]['balance'] += amount
                    Bank.__updateDetails()
                    print('amount is deposited successfully')
    
     def withdrawMoney(self):
          accnumber = input('enter your account number')
          pin = int(input('enter your 4 digit pin'))
          # print(Bank.data)
          userData = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin ]
          if userData == False:
               print('sorry no data found')
          else:
               amount = int(input('enter amount to withdraw'))
               if amount >userData[0]['balance']:
                    print('sory , you have insufficient balance')
               else:
                    # print(userData[0])
                    userData[0]['balance'] -= amount
                    Bank.__updateDetails()
                    print('amount is debited successfully')

     def showDetails(self):
          accnumber = input('enter your account number')
          pin = int(input('enter your 4 digit pin'))
          #  print(Bank.data)
          userData = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin ]
          print('your information are \n\n\n')
          for i in userData[0]:
               print(f'{i} : {userData[0][i]}')

     def updateUserAcount(self):
          accnumber = input('enter your account number')
          pin = int(input('enter your 4 digit pin'))
          #  print(Bank.data)
          userData = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin ]
          if userData == False:
               print('no user found')
          else:
               print('you can only change name , email,and pin')
               print('if you want to change details then enter new details othewise nothig enter')
               newData = {
                    'name': input('enter new name'),
                    'email':input('enter new email'),
                    'pin':int(input('enter new 4 digit pin'))
               }
               if newData['name'] == '':
                    newData['name'] = userData[0]['name']
               if newData['email'] == '':
                    newData['email'] = userData[0]['email']
               if newData['pin'] == '':
                    newData['pin'] = userData[0]['pin']
               newData['age'] = userData[0]['age']
               newData['accountNo'] = userData[0]['accountNo']
               newData['balance'] = userData[0]['balance']
               if type(newData['pin']) == str:
                    newData['pin'] = int(newData['pin'])
               
               for i in newData:
                    if newData[i] == userData[0][i]:
                         continue
                    else:
                         userData[0][i] = newData[i]
               Bank.__updateDetails()
               print('Details updated successfully')
     
     def delete(self):
          accnumber = input('enter your account number')
          pin = int(input('enter your 4 digit pin'))
          #  print(Bank.data)
          userData = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin ]
          if userData == False:
               print('no user data found')
          else:
               check = input('press y for delete account or press n')
               if check == 'n' or 'N':
                    print('bypassed')
               else:
                    index = Bank.data.index(userData[0])
                    Bank.data.pop(index)
                    print('account deleted successfully')
                    Bank.__updateDetails()
user = Bank()
print('press 1 for creating an account')
print('press 2 for deposit  money')
print('press 3 for withdraw money')
print('press 4 for getting  account details')
print('press 5 for update an account details')
print('press 6 for delete an account ')

check = int(input('enter your choice'))

if check == 1:
     user.createAccount()
if check == 2:
     user.depositMoney()
if check == 3:
     user.withdrawMoney()
if check == 4:
     user.showDetails()
if check == 5:
     user.updateUserAcount()
if check == 6:
     user.delete()