# File Handling
# ---------------
# Keyboard <STDIN> -<-- input()---- python ----- print()-->- Monitor(STDOUT)
#                                -------------
#                                    | read/write
#                                    |
#                                  storage(FILE)

# 1. Read data from <FILE> to python -> Display to monitor (STDOUT)
#
# 2. Read data from <STDIN> -> Python -> Create a newFile
#                                        and write data to FILE
#
# 3. Reading data from <file1> ->python ->create/write data to file2
# -------------------------------------------------------------------
# 1. Read data from <FILE> to python -> Display to monitor (STDOUT)
#
# file_object = open(inputFile,mode)
# file_object.read() -> str <or> file_object.readlines() ->list
# file_object.close()
# File Handling
# ---------------
# Keyboard <STDIN> -<-- input()---- python ----- print()-->- Monitor(STDOUT)
#                                -------------
#                                    | read/write
#                                    |
#                                  storage(FILE)

# 1. Read data from <FILE> to python -> Display to monitor (STDOUT)
#
# 2. Read data from <STDIN> -> Python -> Create a newFile
#                                        and write data to FILE
#
# 3. Reading data from <file1> ->python ->create/write data to file2
# -------------------------------------------------------------------
# 1. Read data from <FILE> to python -> Display to monitor (STDOUT)
import os

# print(r"C:\Users\Admin\Documents\training\DAY03\emp.csv")
# print(os.getcwd())
# #
# file_object = open(inputFile,mode)
# file_object.read() -> str <or> file_object.readlines() ->list
# # file_object.close()
# # ----------------------------------------------
# file_object = open(r'C:\Users\Admin\Documents\training\DAY03\emp.csv', 'r')
# print(file_object.read())
# file_object.close()


# fobj = open(r'C:\Users\Admin\Documents\training\DAY03\emp.csv','r')
# fobj.readlines()

# fobj = open(r'C:\Users\Admin\Documents\training\DAY03\emp.csv','r')
# L = fobj.readlines()
# fobj.close()
# print(L)


# 2. Read data from <STDIN> -> Python -> Create a newFile
#                                        and write data to FILE
#
# wobj = open('newFile','w')
# app = 'flask-CRM'
# version = 1.0
# port = 5001
# debugMode = True
# wobj = open('r1.log','w')
# wobj.write('Data-1\n')
# wobj.write(f'App {app} version is:{version}\n')
# wobj.write(f'{app} running port number:{port}\n')
# wobj.write(f'{app} mode is {debugMode}\n')
# wobj.write('-'*25)
# wobj.close()

# 3. Reading data from <file1> ->python ->create/write data to file2
# --------------------------------------------------------------------

# fobj = open(r'C:\Users\Admin\Documents\training\DAY03\emp.csv','r')

# wobj = open('ResultFile','w')

# s = fobj.read() # reading from InputFile
# wobj.write(s)   # writing to ResultFile

# fobj.close()
# wobj.close()


# ContextManager
# -----------------
# with
# as
# ------//python keywords

# with open(r'C:\Users\Admin\Documents\training\DAY03\emp.csv','r') as fobj:
#   L = fobj.readlines()
#   for var in L:
#     print(var.strip())

with open('r2.log','w') as wobj:
  wobj.write('data-1\n')
  wobj.write('data-2\n')
  wobj.write('data-3\n')
  wobj.write('data-4\n')
  wobj.write('data-5\n')

# findstr/grep command demonstration
# --------------
# 1. open and read input file - line by line
# 2. use membership operator - search a pattern
# 3. display matched pattern lines only - if only style
# -------------------
# with open(r'C:\Users\Admin\Documents\training\DAY03\emp.csv','r') as fobj:
#   for var in fobj.readlines():
#     if 'sales' in var:
#       print(var.strip())


with open('s1.csv','w') as wobj:
  with open(r'C:\Users\Admin\Documents\training\DAY03\emp.csv','r') as fobj:
    for var in fobj.readlines():
      if 'sales' in var:
        print(var.strip()) #-------------->>>>> display to monitor
        wobj.write(var) # ----------------->>>>>writing matched contents to file


