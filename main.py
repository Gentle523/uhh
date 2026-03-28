#task_2
'''
try:
    print("start code")
    print("name"+10)
    print(val)
except ZeroDivisionError:
    print("division by zero")
except TypeError:
    print("type error")
print("some code")
print("end code")
'''
#task_3
'''''
try:
    print("hello")
except NameError:
    print("NameError")
else:
    print("something else")
finally:
    print("finally")
'''''
#task 4
'''''
def checker(val):
     if type(val) !=str:
          raise TypeError("val is not a string")
     else:
          print("hello"+val)
checker(10)
'''''
#task 5
'''''
class BuildingError(Exception):
     def  __str__(self):
          return (f"building error.")
def check_material(material,limit):
     if material>=limit:
          print("ok")
     else:
          raise BuildingError(material)
check_material(2,5)
'''
