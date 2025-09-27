# Operators are used to perform operations on variables and values.

# Python operators


# Arithmetic Operators
x = 10
y = 2
print(x + y)        # Addition          -> 12
print(x - y)        # Subtraction       -> 8
print(x * y)        # Multiplication    -> 20
print(x / y)        # Division          -> 5.0
print(x % y)        # Modulus           -> 0
print(x ** y)       # Exponentiation    -> 100
print(x // y)       # Floor Division    -> 5


# Assignment Operators
# +=, -+, *=, /=, %=, //=, **=, &=, |=, ^=, >>=, <<=, :=
# examples of each one, see online....


# Comparison Operators
print(x == y)       # Equal                     -> False
print(x != y)       # Not Equal                 -> True
print(x > y)        # Greater than              -> True
print(x < y)        # Less than                 -> False
print(x >= y)       # Greater than or equal to  -> True
print(x <= y)       # Less than or equal to     -> False


# Logical Operators
# and -> Returns True if both statements are true
print(x < 5 and x < 10)     # False -> because x = 10
# or  -> Returns True if one of the statements is true
print(x > 5 or x < 4)       # True -> because x is greater than 5
# not -> Reverse the result, returns False if the result is true
print(not(x < 5))           # True -> x < 5 is False but it reverse the result


# Identity Operators
x = 5
y = 5
# is     -> Returns True if both variables are the same object
print(x is y)   # True
# is not -> Returns True if both variables are not the same object
print(x is not y)# False


# Membership Operators
x = 'hello'
y = 'hello world'
# in     -> Returns True if a sequence with the specified value is present in the object
print(x in y)       # True
# not in -> Returns True if a sequence with the specified value is not present in the object
print(x not in y)   # False

# Bitwise Operators
# &, |, ^, ~, <<, >> ---- see online.....


# Operators Precedence
# Parentheses
# Exponentiation
# Unary Plus, unary minus, and bitwise NOT
# Multiplication, division, floor division, and modulus
# ..... see online...
