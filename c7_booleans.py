# True or False

print(1 > 9)    # False
print(10 == 10) # True
print(10 < 9)   # False
# <= , >=, ! .... comparision operators ....
# logical operators ---> and, or, not
# operators --- see operators chapter...


a = 200
b = 33
if b > a:
    print('b is greater than a')
else:
    print("b is not greater than a")
# b is not greater than a


print(bool('Hello'))    # True
print(bool(''))         # False
# False values -> empty string(''), 0, empty(list[], tuple(), set{}, dictionary{}), None
# all other values are True in python

print(bool(False), bool(0), bool(None), bool(''), bool(()), bool([]), bool({}))
# False False False False False False False

# One more value, or object in this case, evaluates to False, and that is if you have an 
# object that is made from a class with a __len__ funtion that returns 0 or False:
class myclass():
    def __len__(self):
        return 0

myobj = myclass()
print(bool(myobj))  # False

# function can return boolean value
def myFunction():
    return True

print(myFunction())   # True
if myFunction():
    print("yes")
else:
    print('no')
# yes

# check if variable or object is a specific type --- isinstance() function
x = 200
print(isinstance(x, int))   # True

