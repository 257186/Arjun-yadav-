def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    return a/b

a=float(input("enter a number :"))
b=float(input("enter a another number :"))
print("1.add")
print("2.sub")
print("3.multiply")
print("4.division")
method =input("select operator (1/2/3/4): ")
if method== "1":
  print (a+b)
elif method== "2":
  print (a-b)
elif method== "3":
  print (a*b)
elif method== "4":
  print (a/b)
else:
    print("error")
