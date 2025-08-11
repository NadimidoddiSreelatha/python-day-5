"""
#A polymorphism that occurs during the execution stage is called polymorphism.Method overriding is an example of runtime polymorphism.
#Abstraction:  is the process of hiding certain  details and showing only essential information to the user.
abstraction can be achieved with, abstract classes interfaces
Abstract classes cannot be instantinated
concrete method
SYNTAX:
from abc import ABC
class ClassName(ABC):

"""




# class Parent:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def greet(self):
#         print("Hello")
# class Child(Parent):
#         def sound(self):
#             print(f"I'm {self.name}")

# class Grandchild(child):
#     def sound(self):
#         print("I'm {self.name}. implementing multi level inheritance")


# c1=Child("rahul",1)
# c1.sound()





# class Bank:
#     def __init__(self,ace,balance):
#         self.ace = ace
#         self.__balance = balance
#         print("account created successfully")
#     def get_balance(self):
#         print(self.__balance)
#     def set_balance(self,amount):
#         self.__balance +=amount
# kotak = Bank("saving",1000)
# kotak.set__balance(2000)
# kotak.get_balance()

# # c3=Child("ram",21)
# # c4=Child2("hari",20)



# from abc import ABC,abstractmethod

# class Car(ABC):
#     @abstractmethod
#     def b(self):
#         pass
# class BMW(Car):
#     def b(self):
#         print("breaks applied")
# car1=BMW()
# car1.b()









# class Withdraw(Exception):
#     pass

# balance = 1000
# try:
#     Withdraw=int(input())
#     if Withdraw>balance:
#         raise Withdraw("Insufficient funds")
# except Withdraw as e:
#     print("Error",e)



# try:
#     a="10"/3
#     print(a)
# except ZeroDivisionError as e:
#     print("can't divide by zero",e)
# except ArithmeticError as e:
#     print(e)
# except  ValueError as e:
#     print(e)
# except Exception as e:
#     print(e)
# finally:
#     print("executed")



# class Parent:

#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
    
#     def greet(self):
#         print("Hello")

# class Child(Parent):

#     def sound(self):
#         print(f"I'm {self.name}")


#Single level

# class Parent:

#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
    
#     def greet(self):
#         print("Hello")
# class Child(Parent):

#     def sound(self):
#         print(f"I'm {self.name}")


# class Child2(Parent):
#     def sound(self):
#         print("heirachical inheritance")
#     def Car(self):
#         print("I'm having lambo")
# class Grandchild(Child,Child2):
#     def sound(self):
#         print(f"I'm {self.name}, implementing multi level inheritance")
# c1= Grandchild("rahul",1)
# c1.sound()





# class Child():

#     def sound(self):
#         print(f"I'm {self.name}")


# class Child2():
#     def sound(self):
#         print("heirachical inheritance")

# class Bank:
#     def __init__(self,acc,balance):
#         self.acc = acc
#         self.__balance = balance
#         print("account created successfully")

#     def get_balance(self):
#         print(self.__balance)

#     def set_balance(self,amount):
#         self.__balance +=amount

# kotak = Bank("saving",1000)
# kotak.set_balance(2000)
# kotak.get_balance()
    
    
# c3 = Child("ram",21)
# c4 = Child2("hari",20)
# c3.sound()
# c4.sound()








#Method over loading

def add(a=0,b=0,c=0):
    print(a+b+c)




class Phone:

    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def mobile(self):
        print(f"This is {self.brand} {self.model}")


class Vivo(Phone):

    def call(self):
        print(f"Calling from {self.brand} ...")

class Iqoo(Phone):

    def call(self):
        print(f"Calling from {self.brand} ...")

class Bank:

    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance

    def get_balance(self):
        print(self.__balance)
    
    def set_balance(self,amount):
        self.__balance +=amount

kotak = Bank("Tharun",1000)
kotak.get_balance()
kotak.set_balance(500)
kotak.get_balance()


from abc import ABC,abstractmethod

class Sim(ABC):

    def __init__(self,name):
        self.name = name
    
    @abstractmethod
    def call(self):
        pass

    def sms(self):
        print(f"SMS sent Successfully by {self.name}")

#s1 = Sim("jio")
#s1.sms()


class NegativeWithdraw(Exception):
    pass

balance = 1000

try:
    withdraw = int(input())
    if withdraw>balance:
        raise NegativeWithdraw("Insufficient funds")
except NegativeWithdraw as e:
    print("Error",e)
