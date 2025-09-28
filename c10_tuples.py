# Tuples are used to store multiple items in a single variable.

# A Tuple is a collection which is ordered and unchangeable and allow duplicates.

thistuple = ('apple', 'banana', 'orange')
print(thistuple)    # ('apple', 'banana', 'orange')

new_list = ('apple', 'banana', 'apple', 'banana') # allow duplicates
print(new_list)     # ('apple', 'banana', 'apple', 'banana') 

print(len(new_list))    # 4

this_tuple = ('apple',) # don't forget the comma
print(type(this_tuple)) # <class 'tuple'>

tuple1 = ('apple', 1, True, 23, 3.3, 'banana')
print(tuple1, type(tuple1))     # ('apple', 1, True, 23, 3.3, 'banana') <class 'tuple'>

# tuple() constructor
new_tuple = tuple(('apple', 'banana', 'orange'))
print(type(new_tuple))  # <class 'tuple'>


# access tuple items
print(new_tuple[1])     # banana
print(new_tuple[-2])    # banana

colors = ('blue', 'orange', 'green', 'black', 'white', 'brown', 'pink', 'red', 'yellow')
print(colors[2: 7])     # ('green', 'black', 'white', 'brown', 'pink')  # 7 is excluded 
print(colors[:4])       # ('blue', 'orange', 'green', 'black')
print(colors[-4: -1])   # ('brown', 'pink', 'red')

if 'blue' in colors:
    print('Yes')        # Yes

# update tuples
x = ('banana', 'orange', 'mango')
y = list(x)
y[1] = 'apple'
x = tuple(y)
print(x)    # ('banana', 'apple', 'mango')
# we can update the tuple but can't add new item in tuple because it is unchangable.

# since tuples are immutable, but to append() new items we can use list.
# converting tuple to list and adding the items and then converting back to tuple.

thistuple = ('apple', 'mango', 'orange')
y = list(thistuple)
y.append('kiwi')
thistuple = tuple(y)
print(thistuple)        # ('apple', 'mango', 'orange', 'kiwi')

# add tuple to a tuple
z = ('pineapple',)
thistuple += z
print(thistuple)        # ('apple', 'mango', 'orange', 'kiwi', 'pineapple')

# you cannot remove items in tuple
# so you have to use list
y = list(thistuple)
y.remove('pineapple')
thistuple = tuple(y)
print(thistuple)        # ('apple', 'mango', 'orange', 'kiwi')

# delete the tuple 
del thistuple
# print(thistuple)      # error because the tuple no longer exists

# unpack tuples
fruits = ('apple', 'mango', 'banana')
(a, b, c) = fruits
print(a, b, c)          # apple mango banana

colors = ('blue', 'orange', 'green', 'grey', 'black')
(c1, c2, *c3) = colors
print(c1, c2, c3)       # blue orange ['green', 'grey', 'black']
# *c3 = will take extra items in a list

numbers = (1,2,3,4,5,6)
(n1, *n2, n3) = numbers
print(n1, n2, n3)       # 1 [2, 3, 4, 5] 6


# loop tuples
for x in numbers:
    print(x)
# 1
# 2
# 3
# 4
# 5
# 6
# same as list.... loops

# join tuples
tuple1 = ('a', 'b', 'c')
tuple2 = (1, 2, 3)
tuple3 = tuple1 + tuple2
print(tuple3)       # ('a', 'b', 'c', 1, 2, 3)

tuple4 = tuple1 * 2
print(tuple4)       # ('a', 'b', 'c', 'a', 'b', 'c')

# tuple methods
# count(), index() ... see online.
