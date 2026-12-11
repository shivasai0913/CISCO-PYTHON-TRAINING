# DAY 02 

# # List Tuple Dict set and MD
# # File Handling

# pname = 'Laptop'
# pcost = 59999.45
# pid = 123
# pstatus = True
# # -------------- initialization

# # List - Collection of different types of value
# # -----  [] , index based , slicing , mutable(add/modify/delete)
# # ListName = [list of items]

# prod_info = ['Laptop',59999.45,123,True]
# print(type(prod_info))
# print(len(prod_info))


# L=['Unix','Winx']
# print(len(L)) # 2

# # How to Add new item to an existing list?
# #  1. ListName.append(value) ->None
# #  2. ListName.insert(index,value) ->None
# L.append('DEB15')
# L.append('OL5')
# L.insert(1,'ubuntu')
# print(L)

# # Task 3
# # Write a python program:
# # Create an empty list and display no.of items using len() ->0
# # use - while loop - limit is 5
# #        - read a deviceName from <STDIN>
# #        - append/add input deviceName to an existing list
# # display no.of items ->5
# # using for loop - display list of devices one by one.
# # -----------------------------------------------------------------
# devices = [] # empty list
# print(f'No.of devices:{len(devices)}')

# c = 0
# while(c < 5):
#   dname = input('Enter a device name:')
#   devices.append(dname) # add input data to an existing list
#   c = c + 1
# print(f'\nNo.of devices:{len(devices)}')
# print('List of devices:-')
# for var in devices:
#   print(var)

# TASK 4
#  Given tuple
#  |->Iterate a given tuple
#  |->Display Emp name in Title case
#  |->Display Emp working City in Uppercase
#  |->Calculate Sum of emp's cost and display total cost at the end
#
records = ('101,raj,sales,pune,1000','102,tom,HR,bglore,2000',
           '103,leo,prod,mumbai,3000','104,shan,sales,hyd,4000',
           '105,bibu,prod,chennai,5000')

# total_cost = 0

# for record in records:
#     empid, name, dept, city, cost = record.split(',')

#     print("Emp ID :", empid)
#     print("Emp Name :", name.title())      # Title Case
#     print("Department :", dept)
#     print("City :", city.upper())          # Upper Case
#     print("Cost :", cost)
#     print("-" * 30)

#     total_cost += int(cost)

# print("Total Employee Cost :", total_cost)

# total = 0
# for var in records:
#   eid,ename,edept,ecity,ecost = var.split(',')
#   print(f'Emp name is:{ename.title()}\t City:{ecity.upper()}')
#   total = total + int(ecost)
# else:
#   print('-' * 45)
#   print(f"\t Sum of Emp's Cost is:{total}")
#   print('-' * 45)


# TASK 5
# import <module>
# config_Files = <module>.fx()
# config_Files = ('/etc/f1','/etc/f2','/etc/f3','/etc/f4')
#
# delete 1st index
# append new config C:\\win32\\f1.cfg
# modify 0th index /etc/hosts
# Delete 1st index

# tv = list(config_Files) # typecast to list
# removed_file = tv.pop(1)

# tv.append('C:\\win32\\f1.cfg')
# tv[1] = '/etc/hosts'

# config_Files = tuple(tv) # typecast to tuple

# print(config_Files)


# # List of tuple
# #------------------
# # [(),(),()]

# infra1 = ('Linux','bash','root','16Gb-RAM','i5')
# infra2 = ('OL5','KSH','userA','8Gb-RAM','i3')
# infra3 = ('OL6','TCSH','userB','8Gb-RAM','i7')

# devices = {} # empty dict
# print(f'No.of devices:{len(devices)}')


# # TASK 6
# devices = {} # empty dict
# print(f'No.of devices:{len(devices)}')
# c = 0
# while(c < 5):
#   K = input('Enter a device ID:')
#   if K in devices:
#     print(f'Sorry the device {K} is already exists')
#     continue
#   else:
#     dname = input('Enter a device name:')
#     devices[K] = dname # adding new data to an existing dict

#   c = c + 1
# print(f'\nNo.of devices:{len(devices)}')
# print('List of devices:-')
# for key in devices:
#   print(f'{key} - {devices[key]}')


# Dictionary of list vs List of dictionary
D1 = {'config':['/etc/f1','/etc/f2','/etc/f3']}
#
# dict of list
print(D1['config'][1])

D2 = [{'config':'/etc/f1'},{'config':'/etc/f2'},{'config':'/etc/f3'}]
#
## list of dict
print(D2[1]['config'])


# [Instance-Host]
#  - OS name
#  - vm.cfg
#  - IPAddress
#  - portNumber

# list of dict

# dict of list
D3 = {
    'OS': ['Linux', 'OL5', 'OL6', 'Windows', 'MacOS'],
    'vm_cfg': ['vm1.cfg', 'vm2.cfg', 'vm3.cfg'],
    'IPAddress': ['192.168.1.1', '192.168.1.2', '192.168.1.3'],
    'portNumber': [22, 22, 22]
}

print(D3['OS'][1])
print(D3['vm_cfg'][1])
print(D3['IPAddress'][1])
print(D3['portNumber'][1])

