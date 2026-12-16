import random

# loops 
#   while loop 
i = 1
# while i <= 5:
#     print("Iteration:", i)
#     i += 1

# random number generator and guess the correct number 
target = random.randint(1,50)

while True:
    userChoice = input('Guess a number between 1 to 50 or press Q for quit')
    if userChoice == 'Q' :
        break
    userChoice = int(userChoice)
    if userChoice == target:
        print(f'success : you guess correct number {userChoice}')
        break
    elif userChoice > target:
        print('your guess is too big , take a smaller ')
    else:
        print('your gess is too small , take a bigger')
    
print('====== GAME OVER =====')


#   for loop
# for j in range(1, 6, 1):
#     if j == 3:
#         continue # skip the current iteration
#     else:
#         print("Count:", j)


# for j in range(1, 6, 1):
#     if j == 3:
#         break
#     else:
#         print("Count:", j)

# name = "DABLU KUMAR"
# for char in name:
#     print(char)

# for i in range(0, len(name)):
#     print(name[i])


# prime no check
# n = int(input('enter a number'))
# count = 0
# for i in range(1,n+1):
#     if n%i == 0:   # check number of factors
#         count += 1 
# # print(count)
# if count == 2:
#     print("prime number")
# else:
#     print("not a prime number")