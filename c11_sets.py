# sets are used to store multiple items in a single variable
# A set is a collection which is unordered, unchangeable and unindexed

thisset = {'apple', 'banana', 'mango'}
print(thisset, type(thisset))   # {'apple', 'banana', 'mango'} <class 'set'>

# sets don't allow duplicates

# Once a set is created, you cannot change its items, but you can remove items and add new items.

thisset = {'apple', 'banana', 'apple', 'orange'}
print(thisset)      # {'orange', 'banana', 'apple'} --> unordered

# Note: the values True and 1 are considered the same value in sets, and are treated as duplicates
# same with False and 0
new_set = {'apple', 'banana', 'mango', True, 1, 2}
print(new_set)      # {'banana', True, 2, 'mango', 'apple'}

print(len(new_set)) # 5

# set() constructor 
thisset = set(('apple', 'mango', 'orange'))
print(thisset, type(thisset))   # {'apple', 'mango', 'orange'} <class 'set'>

# You cannot access items in a set by referring to an index or a key
# but you can loop a set and use 'in' keyword

for x in thisset:
    print(x)
# apple
# orange
# mango
print('mango' in thisset)   # True

# you can add new items to set but you cannot change its items (existing)
# add() method

thisset.add('kiwi')
print(thisset)      # {'kiwi', 'mango', 'apple', 'orange'}

# to add items from another set into the current set, use the update() method
fruits = {'apple', 'banana', 'orange'}
tropical = {'mango', 'papaya', 'pineapple'}
fruits.update(tropical)     # same like extend() method of list
print(fruits)               # {'orange', 'mango', 'banana', 'papaya', 'apple', 'pineapple'}

# add any iterable
mylist = ['kiwi', 'watermelon']
fruits.update(mylist)
print(fruits)               # {'apple', 'banana', 'mango', 'watermelon', 'papaya', 'orange', 'kiwi', 'pineapple'}

# remove set items --> remove(), discard()
fruits.remove('watermelon')
fruits.discard('kiwi')
print(fruits)               # {'papaya', 'banana', 'pineapple', 'mango', 'apple', 'orange'}

# difference betweeen discard() and remove():
# if the item to remove does not exist, remove() will raise an error
# if the item to remove doesnot exist, discard() will NOT raise an error

# you can use pop() method but it will be random item

# to delete set
del fruits

# you can loop through sets just like lists
for x in tropical:
    print(x)
# pineapple
# papaya
# mango

# join sets
# union(), update(), intersection(), difference(), symmetric difference()...example see online
# mathematics sets


# frozenset is an immutable version of a set.
# same as sets but elements cannot be added or removed from a frozenset

x = frozenset({'apple', 'banana','orange'})
print(x, type(x))       # frozenset({'apple', 'orange', 'banana'}) <class 'frozenset'>

# frozenset methods
# copy(), difference(, intersection(), "isdisjoint(), issubset(), symmetric_difference(), union()"
# example see online......


# set methods
# add(), clear(), copy(), difference, difference update(), discard(), intersection(), intersection update(), 
# isdisjoint(), issubset(), issuperset(), pop(), remove(), symmetric difference(), symmetric difference update(),
# union(), update()
# examples see online........

