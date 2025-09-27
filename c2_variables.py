x = 5
y = "Hello"
print(type(x))  # <class 'int'>
print(type(y))  # <class 'str'>

x = 'Python'    # x is now Python not 5

x = str(3)
y = float(3)
z = int(3)

print(x, type(x))   # 3 <class 'str'>
print(y, type(y))   # 3.0 <class 'float'>
print(z, type(z))   # 3 <class 'int'>

my_variable = 'hello'   # valid name
# 2my_variable = 'hello'  # invalid variable name error
# my-var = 'hello'      # invalid variable name error

# (a-z, A-Z, 0-9, _) - variable name can contain and it should start with letter or underscore not number
# and no special symbole other than underscore.

# camel case for variables --> my_variable_name
# Pascal case for class name --> MyVariableName

x , y, z = "orange", "mango", "apple"
print(x, y, z)  # orange mango apple

x = y = z = 'apple'
print(x, y, z)  # apple apple apple

fruits = ['apple', 'orange','mango']
x, y, z = fruits
print(x, y, z)  # apple orange mango


x = "Python is awesome"
print(x)        # Python is awesome

num1 = 2
num2 = 5
print(num1 + num2)  # 7

num2 = 'hello'
# print(num1 + num2)  # error

num2 = '32'
print(type(num2))   # str
print(num1 + int(num2))  # 34 

# no need to declare the type of the variable, python is dynamic


