from pathlib import Path
import os

# file handling 
# r - read file
# w - write file if not exists else overwite file content
# a - append to file content if file exists , else create new file
# x - create file , if file exists raise error

# r = open('sample.txt','w')
# r = open('sample.txt','a')
# r = open('sample.txt','x')
# r.write('hello i am appending in file ')


# file crud operations 

def readFileAndFolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i, item in enumerate(items):
        print(i+1, item)

def createFile():
    try:
         readFileAndFolder()
         name = input('enter filename to create : ')
         p = Path(name)
         if not p.exists() :
            with open(p, 'w') as fs:
                data = input('what you want to write in file : ')
                fs.write(data)
            print(F'FILE CREATED WITH NAME {name} SUCCESSFULLY')
         else:
             print('file already exists')
             
    except Exception as error :
        print(f"Error creating file: {error}")

def readFile():
    try:
        readFileAndFolder()
        name = input('enter filename to read : ')
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p, 'r') as fs:
                data = fs.read()
                print('data is ',data)
            print(F'FILE READ WITH NAME {name} SUCCESSFULLY')
        else:
            print('file does not exists')
    except Exception as error :
        print(f'Error reading file : {error}')
    
def updateFile():
    try:
        readFileAndFolder()
        name = input('enter filename you want to update : ')
        p = Path(name)
        if p.exists() and p.is_file():
            print('press 1 for changing the name of file')
            print('press 2 for overwite the content of file')
            print('press 3 for appending the content in file')
            res = int(input('enter your choice : '))
            if res == 1:
                newName = input('enter new file name : ')
                p2 = Path(newName)
                p.rename(p2)
            if res == 2:
                with open(p, 'w') as fs:
                    data = input('enter new content to overwrite : ')
                    fs.write(data)
            if res == 3:
                with open(p, 'a') as fs:
                    data = input('enter content to append : ')
                    fs.write(data)
            print(F'FILE UPDATE WITH NAME {name} SUCCESSFULLY')
        else:
            print('file does not exists')
    except Exception as error :
        print(f'Error reading file : {error}')

def deleteFile():
    try:
        readFileAndFolder()
        name = input('enter filename to delete : ')
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
            print(F'FILE DELETED WITH NAME {name} SUCCESSFULLY')
        else:
            print('file does not exists')
    except Exception as error :
        print(f'Error deleting file : {error}')

print('press 1 for create a file ')
print('press 2 for read a file ')
print('press 3 for update a file ')
print('press 4 for delete a file ')

check =  int(input('enter your choice : '))

if check == 1:
    createFile()
if check == 2:
    readFile()
if check == 3:
    updateFile()
if check == 4:
    deleteFile()