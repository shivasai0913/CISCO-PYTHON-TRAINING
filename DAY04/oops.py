# OOPs
# -------
# class
# # object
# # methods
# # inheritance

# # class - type
# # attributes
# # class className:
# #   attributes

# # python user defined class is mutable
# #                             ---------
# # using className - we can access class attributes
# #
# class product:
#   pid = 101
#   pcost = 990.32
#   pstatus = True

# print(type(product))
# print(type(int),type(float),type(list),type(bool))

# print(product.pid)
# print(product.pcost,product.pstatus)

# class product:
#   pid = 101
#   pcost = 990.32
#   pstatus = True

# print(product.pid)
# product.pid = 505 # we can modify an existing attribute - value
# print(product.pid)


# product.vendor = "cisco" # creating new attribute to an existing 

# print(product.vendor)

# del(product.pid) # we can delete an existing attribute 

# class box:  
#   box_id = 105

# print(box.box_id) # 105

# box.box_id = 505
# print(box.box_id) # 505

# box.box_id = 'B123'
# print(box.box_id) # 'B123'

# print(box.__dict__,"\n")


'''
     +-------------------+
     | [   ]    [] []    |
     |        (WHITE)    |   <== blueprint sheet - class
     |                   |
     +-------------------+

+--------------+    +--------------+
| [  ]  [ ] [] |    | [ ] [ ] []   |
|   (WHITE)    |    |  (WHITE)     |  .....    Building-N
+--------------+    +--------------+
 Building-1          Building-2
 1st Block           2nd Block
#  0x1234              0x4567

# '''

# class box:
#   bid = 101

# print(box)
# print(box())
# print(box())

# class box:
#   bid = 101


# obj1 = box()
# obj2 = box()
# print(obj1.bid)
# print(obj2.bid)

# box.bid = 505 # using className
# print('')
# print(obj1.bid)
# print(obj2.bid)

# obj1.bid = 'B-123' # object basedinitialization
# obj2.bid = 'B-456' # object based initialization

# box.bid = 404
# print(obj1.bid)
# print(obj2.bid)

# # -----------------------------------------------------
# class Cname:
#   var = 120

#   obj1 = Cname()
#   obj2 = Cname()


# class box:
#   def f1(self):
#     print("self=",self)

# obj1 = box()
# print("obj1=",obj1)
# obj1.f1() # f1(obj1)
# print('')
# obj2 = box()
# print("obj2=",obj2)
# obj2.f1() # f1(obj2)

# class product:
#   pcost = 100.0
#   def f1(self,pc):
#     print("B:",self.pcost) # 100.0
#     self.pcost = pc # self.pcost =500

# obj1 = product()
# print("A:",obj1.pcost)   # 100.0
# obj1.f1(500) # f1(obj1,500)
# print("C:",obj1.pcost)   # 500

# obj2 = product()
# print("D:",obj2.pcost)   # 100.0
# obj2.f1(300)
# print("E:",obj2.pcost)   # 300


# -------------------------EMPLOYEE DETAILS USING OOPS-----------
# class Employee:
#   def __init__(self, eid, ename, esal):
#     self.eid = eid
#     self.ename = ename
#     self.esal = esal 
#     print("Employee Created:", self.eid, self.ename, self.esal)

#   def display(self):
#     print("Employee ID:", self.eid)
#     print("Employee Name:", self.ename)
#     print("Employee Salary:", self.esal) 

# obj1 = Employee(101, "shiva", 50000)
# obj1.display()

# obj2 = Employee(102, "ramu", 60000)
# obj2.display() 



# ----------------------BLOOD ENROLLMENT-----------
# class Enrollment:
#   emp_name = ''
#   emp_DOB = ''
#   emp_Bgroup = ''
#   def initialization(self,en,edb,ebg):
#     self.emp_name = en
#     self.emp_DOB = edb
#     self.emp_Bgroup = ebg
#     print('Enrollment is done')
#   def display(self):
#     print(f'Emp name is:{self.emp_name}')
#     print(f'DOB:{self.emp_DOB} BloodGroup:{self.emp_Bgroup}')

# # Example usage
# obj3 = Enrollment()
# obj3.initialization("shiva", "01-01-1990", "O+")
# obj3.display()

# obj4 = Enrollment()
# obj4.initialization("ramu", "02-02-1992", "A+")
# obj4.display()

# --------------------------------------------------------
# '''
# class DBI:
#   def connect(self,...):
#     '''DB Connection '''
#   def method1(self):
#     '''Query1'''
#   def method2(self):
#     '''Query2'''

# obj = DBI()
# obj.connect(.....)
# obj.method1()

# objX = DBI()
# objX.method1() <=== in OOPs - Valid Call
#          <------------in DB - Error
# '''

from itertools import product


class Enrollment:
  def __init__(self,en,edb,ebg):
    self.emp_name = en
    self.emp_DOB = edb
    self.emp_Bgroup = ebg
    print('Enrollment is done')
  def display(self):
    print(f'Emp name is:{self.emp_name}')
    print(f'DOB:{self.emp_DOB} BloodGroup:{self.emp_Bgroup}')

obj1 = Enrollment('Arun','1st Jan','A+')
obj1.display()

obj2 = Enrollment('Bala','2nd Feb','B+')
obj2.display()

obj3 = Enrollment('Chitra','3rd Mar','O-')
obj3.display() 

# -------------------------------------------------------
# __init__
# __del__
# __str__
# '''
# >>> class box:
# ...     def method1(self):
# ...         print("This is non-constructor")
# ...
# >>> box()
# <__main__.box object at 0x0000022E4C5178C0>
# >>>
# >>> var = 10
# >>> print(var)
# 10
# >>> del(var)
# >>>
# >>> class box:
# ...     def __init__(self):
# ...         print("Welcome")
# ...     def __del__(self):
# ...         print("Thank you")
# ...         del(self)
# ...
# >>> obj = box()
# Welcome
# >>> del(obj)
# Thank you
# >>> obj = box()
# Welcome
# >>> exit()
# Thank you

# C:\Users\karth>


class box:
  def __init__(self,a):
    self.a = a
  def __str__(self):
    return self.a

obj1 = box('Hello')
str(obj1) # obj1.__str__()

class box:
  def __init__(self,a):
    self.a = a
  def __str__(self):
    return str(self.a)

  class product:
    pid = 101
    pname = 'Laptop'
    def f1(self):
      pass

product.__dict__



# --------------------COLLABLE--------------
# A callable is any object in Python that can be called using parentheses.
# Functions, methods, and classes are examples of callables.
# You can check if an object is callable using the callable() function.

class box:
  def __init__(self):
    self.a = "Hello"
  def __str__(self):
    return self.a

obj = box()
# obj() TypeError: 'box' object is not callable

print(callable(obj))  # False
print(callable(box))  # True

