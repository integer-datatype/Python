# Python Collections (Arrays)
# List, Tuple, Set, Dictionary

# List are used to store multiple items in a single variable.

thislist = ['apple', 'banana', 'orange']
print(thislist)     # ['apple', 'banana', 'orange']

# List items are ordered, changeable, and allow duplicate values.
# index starts with 0

thislist = ['apple', 'mango', 'apple', 'orange']
print(thislist)     # ['apple', 'mango', 'apple', 'orange'] -> duplicates (apple)

print(len(thislist))# 4

# List can store any data type
list1 = ['apple', 'orange']
list2 = [1, 2, 3, 4, 5]
list3 = [True, False, False]
list4 = [2, 3, 'apple', True, 2.23, ['mango', 'orange']]

print(type(list2))      # <class 'list'>

# list() constructor
new_list = list(('blue', 'green', 'yellow'))
print(new_list)         # ['blue', 'green', 'yellow']


# access list items
print(new_list[1])      # green
print(new_list[-1])     # yellow

# range of indexes  --- same as slicing of strings
print(new_list[:3])     # ['blue', 'green', 'yellow']

# check if  item exists
print('blue' in new_list)# True

# change list items
new_list[2] = 'pink'
print(new_list)         # ['blue', 'green', 'pink'] -> yellow is removed and pink is added to its place.

new_list[1:3] = ["red", 'orange', 'brown']
print(new_list)         # ['blue', 'red', 'orange', 'brown'] -> extra names will get added aftr the specified places

# insert items to specific index
new_list.insert(2, 'purple')
print(new_list)         # ['blue', 'red', 'purple', 'orange', 'brown']

# add list items -- to the end of the list
new_list.append('pink')
new_list.append('green')
print(new_list)         # ['blue', 'red', 'purple', 'orange', 'brown', 'pink', 'green']

# extend list -> to append elements from another list to the current list. -> extend()
fruits = ['apple', 'banana']
tropical = ['mango', 'pineapple', 'papaya']
fruits.extend(tropical)
print(fruits)       # ['apple', 'banana', 'mango', 'pineapple', 'papaya']
# the extend() method does not have to append lists, you can add any iterable object (tuples, sets, dictionary, etc)

# Remove specified item -> remove()
fruits.remove('banana')
print(fruits)       # ['apple', 'mango', 'pineapple', 'papaya']

# Remove specified index -> pop(index) or pop() -- last item
fruits.pop(-1)      # removed papaya
print(fruits)       # ['apple', 'mango', 'pineapple']
fruits.pop()        # last item pineapple
print(fruits)       # ['apple', 'mango']

# the del keyword also removes the specified index.
colours = ['blue', 'green', 'orange', 'pink']
del colours[1]
print(colours)      # ['blue', 'orange', 'pink']

# The del keyword can also delete the list completely
del colours
# print(colours)      # error;

# the clear() method empties the list
new_colors = ['blue', 'orange']
new_colors.clear()
print(new_colors)    # []


# loop list
colors = ['blue', 'orange', 'green']
for x in colors:
    print(x)
# blue
# orange
# green

for i in range(len(colors)):
    print(colors[i]) # same as above result

i = 0
while i < len(colors):
    print(colors[i])
    i = i + 1
# same as above result

[print(x) for x in colors] # same as above result


# List Comprehension --> new list based on the values of existing list. (short form)
fruits = ['apple', 'banana', 'mango', 'kiwi']
# a new list with fruits containing the letter 'a' in the name
newlist = [x.upper() for x in fruits if 'a' in x] # you can apply string methods and etc.
print(newlist)  # ['APPLE', 'BANANA', 'MANGO']

# syntax
# newlist = [expression for item in iterable if condition == True]
# iterable can be any iterable object, like a list, tuple, set, etc

newlist = [x for x in range(10)]
print(newlist)  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]


# sort list 
thislist = ['orange', 'mango', 'apple']
thislist.sort()
print(thislist) # ['apple', 'mango', 'orange']

numbers = [34, 2, 53, 23, 98, 100]
numbers.sort(reverse = True)
print(numbers)  # [100, 98, 53, 34, 23, 2]

# customize sort function by using keyword argument key = function
def myfunc(n):
    return abs(n - 50) # closest number to 50

thislist = [100, 50, 65, 82, 23]
thislist.sort(key = myfunc)
print(thislist) # [50, 65, 23, 82, 100]

# sort() method is case sensitive, resulting capital letters being sorted before lower case letters
thislist = ['banana', 'Orange', 'Kiwi', 'cherry']
thislist.sort(key = str.lower)
print(thislist) # ['banana', 'cherry', 'Kiwi', 'Orange']

thislist.reverse()
print(thislist) # ['Orange', 'Kiwi', 'cherry', 'banana']


# You cannot copy a list simply by typing list2 = list1, because: list2 will only be a reference to list1, and changes
# made in list1 will automatically also be made in list2
# use copy() method
mylist = thislist.copy()
thislist.clear()
print(thislist) # []
print(mylist)   # ['Orange', 'Kiwi', 'cherry', 'banana']

# also you can make a copy with the list() method
mylist = list(thislist)
# or use the slice operator
mylist = thislist[:]

# Join two lists
list1 = ['a', 'b', 'c']
list2 = [1, 2, 3]
list3 = list1 + list2
print(list3)    # ['a', 'b', 'c', 1, 2, 3]

# or append for joining the list
for x in list2:
    list1.append(x)
print(list1)    # ['a', 'b', 'c', 1, 2, 3]

# or extend()

# list methods() 
# append(), clear(), copy(), count(), extend(), index(), insert(), pop(), remove(), reverse(), sort()


