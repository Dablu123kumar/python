# # class
# class Factory:

#     a = 12 # attribute

#     def display(self): # method
#         print('this is factory class')
#     print('inside class body')

# # print(Factory().a) # accessing attribute
# # Factory().display() # calling method


# # objects 
# f1 = Factory()
# print(f1.a) # accessing attribute using object
# f1.display() # calling method using object


# constructor 
# all classes have a functin called __init__ which is executed when the class is initiated or object is created
# self represents the current instance of the class and is used to access variables that belongs to the class
# 


# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def average(self):
#         sum = 0
#         for mark in self.marks:
#             sum += mark
#         print(f'Average marks of {self.name} is {sum/3}')
        
# s1 = Student('Alice',[55,68,79])
# s1.average()


# static methods 
# static methods are methods that are bound to the class and not the object of the class and they do not require a class instance creation and don't use self or cls parameter
# class Math:
#     @staticmethod   # decorator
#     def add(x,y):
#         return x + y

#     @staticmethod
#     def multiply(x,y):
#         return x * y
# print(Math.add(5,10))
# print(Math.multiply(5,10))


# Abstraction 
# Abstraction is the concept of hiding the complex implementation details and showing only the essential features of the objects to the user
# Abstraction can be achieved using abstract classes and interfaces

# class Car:
#     def __init__(self):
#          self.clutch = False
#          self.accelerator = False
    
#     def start(self):
#         self.clutch = True # hide internal details
#         self.accelerator = True # hide internal details
#         print('car started')
    
# c1 = Car()
# c1.start()



# Encapsulation
# Encapsulation is the concept of wrapping data and methods into a single unit or class and restricting access to some of the object's components
# This is done to prevent the accidental modification of data
# class BankAccount:
#     def __init__(self,balance,account_number):
#         self.balance = balance
#         self.account_number = account_number
#     def debit(self,ammount):
#         if ammount > self.balance:
#             print('Insufficient balance')
#             print(f'total balance is {self.get_balance()}')
#         else:
#             self.balance -= ammount
#             print(f'Debited {ammount},  and total balance is {self.get_balance()}')
            
#     def credit(self,ammount):
#         self.balance += ammount
#         print(f'Credited {ammount} and total balance is {self.get_balance()}')
        
#     def get_balance(self):
#         return self.balance
    
    
# account  = BankAccount(10000,'210345879542136')
# account.debit(1000)
# account.credit(500)
# print(account.get_balance())


# private attributes and methods 
# Private attributes and methods are those that cannot be accessed or modified directly from outside the class
# They are defined by prefixing the attribute or method name with double underscores (__)
# class Person:
#     def __init__(self,name,age):
#         self.__name = name  # private attribute
#         self.__age = age    # private attribute
    
#     def __display(self):   # private method
#         print(f'Name: {self.__name}, Age: {self.__age}')
    
#     def show(self):
#         self.__display()   # accessing private method within the class

# p1 = Person('John',30)
# p1.show()  # accessing public method which in turn accesses private method 



# Inheritance
# Inheritance is a mechanism where a new class inherits the properties and behavior (methods) of an existing class
# The existing class is called the parent class or base class, and the new class is called the child class or derived class
# class Animal:  # parent class
# class Car: # parent class
#     @staticmethod
#     def start():
#         print('car started')
#     @staticmethod
#     def stop():
#         print('car stopped')
        
# class ElectricCar(Car): # child class inheriting from Car
#     @staticmethod
#     def charge():
#         print('car is charging')
        
        
# ecar = ElectricCar()
# ecar.start() # inherited method
# ecar.charge() # child class method
# ecar.stop() # inherited method

# multilevle inheritance 
# class Car: # parent class
#     @staticmethod
#     def start():
#         print('car started')
#     @staticmethod
#     def stop():
#         print('car stopped')
        
# class ElectricCar(Car): # child class inheriting from Car
#     @staticmethod
#     def charge():
#         print('car is charging')
        
# class Tesla(ElectricCar): # grandchild class inheriting from ElectricCar
#     @staticmethod
#     def autopilot():
#         print('autopilot mode activated')
        
# ecar = Tesla()
# ecar.start() # inherited method
# ecar.charge() # child class method
# ecar.stop() # inherited method
# ecar.autopilot() # grandchild class method



# multiple inheritance 
# class Camera:
#     @staticmethod
#     def click():
#         print('photo clicked')
        
# class Phone:
#     @staticmethod
#     def call():
#         print('calling...')
        
# class SmartPhone(Camera,Phone): # inheriting from multiple classes
#     @staticmethod
#     def browse():
#         print('browsing internet')
        
# sphone = SmartPhone()
# sphone.click() # inherited method from Camera
# sphone.call() # inherited method from Phone
# sphone.browse() # method of SmartPhone


# class methods 
 # a class method is a method that is bound to the class and not the object of the class and it takes cls as the first parameter which refers to the class itself
 # note static  methods can't access or modify class state and generall for utility 
 
# class Person:
#      name = 'Unknown' # class attribute
#      age = 0
#     #  def change(self,name,age):  # this is instance method
#     #      self.__class__.name = name
#     #      self.__class__.age = age
#      @classmethod  # this is class methos known by decorator 
#      def change_details(cls,name,age):
#          cls.name = name
#          cls.age = age
         
# p1  = Person()
# p1.change_details('Dablu',22)
# # p1.change('karan',23)
# print(p1.name,p1.age)
# print(Person.name,Person.age)


#Properties decorator
# Properties decorator is used to define getter, setter and deleter methods for a class attribute
 
# class Student:
#     def __init__(self,phy,chem,maths):
#         self.phy = phy
#         self.chem = chem
#         self.maths = maths
        
        
#     @property
#     def precentage(self):
#         return str((self.phy + self.chem + self.maths)/3) + '%'
    
# stu1 = Student(85,90,95)
# print(stu1.precentage) 
# stu1.phy = 99
# print(stu1.precentage)
 
 
 
 # pollymorphism  
 #  pollymorphism means many forms it allows methods to do different things based on the object it is acting upon
 
#  1 operator overloading 
# class Add:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
#     def show(self):
#         return self.a +self.b
# A = Add(2,9)
# print(A.show())
# A1 = Add('hello','world')
# print(A1.show())

# for complex number  basic methods 
# class Complex:
#     def __init__(self,real,img):
#         self.img = img
#         self.real = real
        
#     def showNumber(self):
#         print(f'real no. is {self.real}i and imagenery no. is {self.img}j')
#     def add(self,num2):
#         newReal = self.real + num2.real
#         newImg = self.img + num2.img
#         return Complex(newReal, newImg)
    
# num1 = Complex(2,5)
# num1.showNumber()
# num2 = Complex(3,8)
# num2.showNumber()
# num3 = num1.add(num2)
# num3.showNumber()

# by using dunder methods  __name__

class Complex:
    def __init__(self,real,img):
        self.img = img
        self.real = real
        
    def showNumber(self):
        print(f'real no. is {self.real}i and imagenery no. is {self.img}j')
    def __add__(self,num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)
    
    def __sub__(self,num2):
        newReal = self.real - num2.real
        newImg = self.img - num2.img
        return Complex(newReal, newImg)
    
num1 = Complex(2,5)
num1.showNumber()
num2 = Complex(3,8)
num2.showNumber()
# num3 = num1+num2
num3 = num1-num2
num3.showNumber()
