# Python supports the usual logical conditions from mathmatics:
# a == b
# a != b
# a > b
# a < b
# a >= b
# a <= b
# and , or, not
# These conditions can be used in several ways, most commonly in 'if statements' and loops

a = 33
b = 200
if b > a:
    print('b is greater than a')    # b is greater than a
# indentation is important

# elif -> 'if the previous conditions were not true, then try this condition.
a = 33
b = 33
if b > a:
    print('b is greater than a')
elif a == b:
    print('a and b are equal')
# a and b are equal

# else -> catches anything which isn't caught by the preceding conditions.
a = 200
b = 33
if b > a:
    print('b is greater than a')
elif a == b:
    print('a and b are equal')
else:
    print('a is greater than b')
# a is greater than b


# short hand if
if a > b: print('a is greater than b') # a is greater than b

# short hand if else
a = 2
b = 330
print('a') if a > b else print('b')    # b
# also know as Ternary operators or Conditional expressions

a = 330
b = 330
print('A') if a > b else print('=') if a == b else print('B') # =

# and
a = 200
b = 33
c = 500
if a > b and c > a:
    print('Both conditions are True')  # Both conditions are True

# or
a = 200
b = 33
c = 500
if a > b or a > c:
    print('At least one of the condition is True') # At least one of the condition is True

# not
a = 33
b = 200
if not a > b:
    print('a is not greater than b')    # a is not greater than b

# nested if
x = 41
if x > 10:
    print('Above ten,')
    if x > 20:
        print('and also above 20!')
    else:
        print('but not above 20.')
# Above ten,
# and also above 20!

# pass statement
# if statement cannot be empty so use pass statement, also for loop.
a = 33
b = 200
if b > a:
    pass
