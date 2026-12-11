# # To add new data to an existing dict
# # dictname['newKey'] = value
# #  <or>
# # dictname.setdefault('newKey',value)
# d = {'K1':'V1','K2':'V2'}
# d.setdefault('K3','V3')
# # print(d)
# print(d.get('K3'))

# print(d)

# for var in d:
#     print(var, end=' ')
#     d.keys()

# print(d.keys())
# print(d.values())

# ---------------------FUNCTIONS----------------------- 
# Function
# ------------
# Code block - set of statements/code/instruction
# Code reusable
# 1. function definition
#  ----------------------
#  def functionName():
#       ......
# def <-- keyword
# ---
# 2. function call - to invoke a definition
# functionName()

fobj = open('r1.log','r')
s1 = fobj.read()
fobj.close()
print(s1)
print('other operation-1')
fobj = open('r1.log','r')
s1 = fobj.read()
fobj.close()
print(s1)
print('next operation-2')
print('End of the line')


# -----------------------------
# Function to read and display contents of r1.log
def f1():
  fobj = open('r1.log','r')
  s = fobj.read()
  fobj.close()
  print(s)

f1()
print('other operation-1')
f1()
print('Next operation-2')
print('End of the line')

# ----------------------
# Function to read and display contents of a file
fobj = open('r1.log','r')
s1 = fobj.read()
fobj.close()

fobj = open('r2.log','r')
s2 = fobj.read()
fobj.close()

fobj = open(r'C:\Users\Admin\Documents\training\DAY03\emp.csv','r')
s3 = fobj.read()
fobj.close()

# ----------------------

def f1(fname):
  fobj = open(fname,'r')
  s = fobj.read()
  fobj.close()
  print(s)

f1('r1.log') # 1st call
print('other operation-1')
f1('r2.log') # 2nd call
f1(r'C:\Users\Admin\Documents\training\DAY03\emp.csv') # 3rd call
print('Next operation-2')
print('End of the line')




# ------------------------------------

def f1(a1,a2): # Required Arguments
  print("a1=",a1,"a2=",a2)

# f1() TypeError: f1() missing 2 required positional arguments: 'a1' and 'a2'
# f1(100) TypeError: f1() missing 1 required positional argument: 'a2'
# f1(10,20,30) TypeError: f1() takes 2 positional arguments but 3 were given
f1(100,200)
f1('Data1',True)
f1([],[])

# ------------------------------------
def f1(a1=True,a2=100): # default arguments
  print("a1=",a1,"a2=",a2)

f1()
f1(450)
f1(15,25)
#f1(1,2,3) TypeError: f1() takes from 0 to 2 positional arguments but 3 were given



# --------------------------
L = []
L.append('data1')
L.append(['D1','D2'])
# L.append() # Error
# L.append("D1","D2") # Error
####
L.pop(1)
L.pop()

# def pop(index = -1):
#

# L.pop(1,2) # Error

# Task-1
# ----------
# 1. Create an empty dict
# 2. read a networks.cfg file - read line by line
#     split each line into multiple values based on =
#     initialize splitted values to dict(Key:value)
# 3. display - dict key:value
# 4. update:
#       onboot=true
#       botoproto=static
#    add:
#      IPADDR=10.20.30.40
#      PREFIX=24
#      DOMAIN=example.com
#      DNS1=122.344.55.55
#      DNS2=333.444.23.44
# 5. display - updated dict
# 6. create a new network config file(ex: new_networks.cfg)
# 7. write updated dict data -> new_networks.cfg file
#                                (INI format) onboot=true
#-------------------------------------------------------------------------