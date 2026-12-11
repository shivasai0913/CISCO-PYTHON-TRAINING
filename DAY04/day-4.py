# lambda - unnamed function
# list comprehension - list append operation
# |
# generator
# ---------
# |-> function returns an iterator
#                             |-> 1. next(obj)...StopIteration
#                             | <or>
#                             |-> 2. using for loop
#                             | <or>
#                             |-> 3. type cast to list -> list(obj)

def f1():
  yield 10
  yield 10+20
  yield "D1","D2"
  yield "D1",["F1","F2"],["F3","F4"]

print(type(f1))
print(type(f1())) 

genObj = f1()
print(next(genObj))
print(next(genObj))
print(next(genObj))
print(next(genObj))


genObj = f1()
for var in genObj:
  print(var)

genObj = f1()
list(genObj)

# map(function,collection) ->generator
list(map(lambda a:a+100,[10,20,30,40,50]))

list(map(lambda a:a,open("C:/Users/Admin/Documents/training/emp.csv")))

list(map(lambda a:a.split(','),open("C:/Users/Admin/Documents/training/emp.csv")))


import pandas as pd  # pyright: ignore[reportMissingModuleSource]
pd.read_csv("C:/Users/Admin/Documents/training/emp.csv")

df = pd.read_csv("C:/Users/Admin/Documents/training/emp.csv")
df[['ename','ecity']]

df = pd.read_csv("C:/Users/Admin/Documents/training/emp.csv")
df.loc[1:5] # from 1st row to 5th row

df = pd.read_csv("C:/Users/Admin/Documents/training/emp.csv")
df.loc[1:5][['ename','ecity']]