# list []my_list = [1, 2, 3, 4, 5] mutable, ordered,multiple data types stored , hetrogeneous
# my_list = [1, 2, 3, 4, 5]

# list methods
# my_list.append(22)   # adds element to the end
# my_list.remove(3)    # removes first occurrence of element
# my_list.insert(2, 99) # inserts 99 at index 2
# my_list.pop()        # removes and returns last element
# my_list.sort()      # sorts the list in ascending order
# my_list.reverse()   # reverses the list

# print(my_list)

# l = [1, -2, 3, -4, 5,-6,39,-45]
# print('positive numbers is ')
# for i in l:
#     if i>0:
#         print(i)
# print('negative numbers is ')
# for i in l:
#     if i<0:
#         print(i)

# list = [1, 2, 3, 4, 5]
# sum = 0
# for i in list:
#     # print(i)
#     sum += i
# # mean = sum / len(list)    # result is 3.0
# mean = sum // len(list)    # result is 3
# print('Mean is:', mean)

list = [1, 2, 3, 23, 4, 5]
# largest = 0
# for i in range(len(list)):
#     if list[i] > largest:
#         largest = list[i]
# print('Largest number is:', largest)

# largest = 0
# second_largest = 0
# for i in range(len(list)):
#     if list[i] > largest:
#         second_largest = largest
#         largest = list[i]
#     elif list[i] > second_largest and list[i] != largest:
#         second_largest = list[i]

# print(f"largest is {largest} and second largest is {second_largest}")


tupple = (1, 2, 3, 4, 5)  # immutable, ordered, hetrogeneous = multiple data type ,duplicate elements allowed


a = {1, 2, 3, 4, 5}  # mutable, unordered, hetrogeneous, duplicate elements not allowed
b = {4,5,6,7,8}
# set methods 
# print(a.union(b))
# print(a.intersection(b))
# print(a.difference(b))
# print(b.difference(a))
# print(b.symmetric_difference(a))

# dictionary 
d = {'name': 'John', 'age': 30, 'city': 'New York'}  # mutable, ordered (from python 3.7), hetrogeneous
print(d['name'])  # access value by key
d['age'] = 31  # update value
d['country'] = 'USA'  # add new key-value pair
print(d)