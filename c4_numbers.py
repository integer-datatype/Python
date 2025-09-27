# int, float, complex

x = 1       # int
y = 23.8    # float
z = 3 + 7j  # complex
print(type(x),' --- ', type(y), ' --- ', type(z))
# <class 'int'>  ---  <class 'float'>  ---  <class 'complex'>


# int or integer -> whole numbers, positive, negative - without decimals or unlimited length.
num1 = 2342323423453434345
num2 = -234234
num3 = 0
print(type(num1), ' === ', type(num2), ' === ', type(num3))
# <class 'int'>  ===  <class 'int'>  ===  <class 'int'>


# float or floating point number -> positive or negative, containing one or more decimals.
# for scientific numbers use 'e' to indicate the power of 10
num1 = 1.023
num2 = 23.234
num3 = -234.3e234
print(type(num1), ' === ', type(num2), ' === ', type(num3))
# <class 'float'>  ===  <class 'float'>  ===  <class 'float'>


# complex numbers are written with a 'j' as the imaginary part:
num1 = 3 + 5j
num2 = 5j
num3 = -23j
print(type(num1), ' === ', type(num2), ' === ', type(num3))
# <class 'complex'>  ===  <class 'complex'>  ===  <class 'complex'>


# convert from one type to another:
x = 1   # int
y = 2.8 # float
z = 1j  # complex

a = float(x)        # convert from int to float
b = int(y)          # convert from float to int
c = complex(x)      # convert from int to complex

print(a, type(a), ' === ', b, type(b), ' === ', c, type(c))
# 1.0 <class 'float'>  ===  2 <class 'int'>  ===  (1+0j) <class 'complex'>


# random number
# random() function from module random

import random
print(random.randrange(1, 10)) # random numbers between 1 to 9 --> 10 is excluded...