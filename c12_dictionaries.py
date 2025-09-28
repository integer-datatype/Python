# Python dictionaries
# Dictionaries are used to store data values in key:value pairs

# A dictionary is a collection which is ordered, changeable and do not allow duplicates

thisdict = {
    'brand': 'Ford',
    'model': 'Mustang',
    'year': '1964'
}
print(thisdict)     # {'brand': 'Ford', 'model': 'Mustang', 'year': '1964'}

# dictionary items
print(thisdict['brand'])    # Ford

thisdict = {
    'brand': 'Ford',
    'model': 'Mustang',
    'year': '1964',
    'year': '2020'
}
print(thisdict)     # {'brand': 'Ford', 'model': 'Mustang', 'year': '2020'} 
# duplicates are not allowed so new value of the same name is stored, old value is removed

print(len(thisdict)) # 3

# dictionary items can be of any type
thisdict = {
    'brand': 'Ford',
    'electric': False,
    'year': 1964,
    'colors': ['red', 'white', 'blue']
}
print(thisdict)     # {'brand': 'Ford', 'electric': False, 'year': 1964, 'colors': ['red', 'white', 'blue']}

print(type(thisdict))    # <class 'dict'>

# dict() constructor -- you can avoid the quotes for keys
person = dict(name = 'John', age = 36, country = 'Norway')
print(person)       # {'name': 'John', 'age': 36, 'country': 'Norway'}

# access the items of dictionary
print(person['name'])       # John

# get() method
x = person.get('age')       
print(x)                    # 36

# keys() method --> will return the keys
x = person.keys()
print(x)                    # dict_keys(['name', 'age', 'country'])

# values() method --> will return the values
y = person.values()
print(y)                    # dict_values(['John', 36, 'Norway'])


car = {
    'brand': 'Ford',
    'model': "Mustang",
    'year': 1964
}
x = car.keys()
print(x)        # before the change # dict_keys(['brand', 'model', 'year'])

car['color'] = 'white'
print(x)        # after the change  # dict_keys(['brand', 'model', 'year', 'color'])


# items() method --> will return each item
x = car.items()
print(x)        # dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964), ('color', 'white')])

# 'in' keyword for checking the key
if 'model' in car:
    print('Yes')    # Yes
# 'in' keyword for checking the value
if 'Mustang' in car.values():
    print('Yes')    # Yes


# change values
car['year'] = 2018
print(car)      # {'brand': 'Ford', 'model': 'Mustang', 'year': 2018, 'color': 'white'}

# update() method -> The argument must be a dictionary, or an iterable object with key:value pairs
car.update({'year': 2020})
print(car)      # {'brand': 'Ford', 'model': 'Mustang', 'year': 2020, 'color': 'white'}

# add dictionary items
car['fuel'] = 'petrol'
print(car)      # {'brand': 'Ford', 'model': 'Mustang', 'year': 2020, 'color': 'white', 'fuel': 'petrol'}

car.update({'new car': 'new car'})    # this can also add a new element it it is not present
print(car)      # {'brand': 'Ford', 'model': 'Mustang', 'year': 2020, 'color': 'white', 'fuel': 'petrol', 'new car': 'new car'}

# remove items -> pop() method removes the item with the specified key name
car.pop('new car')
print(car)      # {'brand': 'Ford', 'model': 'Mustang', 'year': 2020, 'color': 'white', 'fuel': 'petrol'}

# popitem() method removes the last inserted item
car.popitem()
print(car)      # {'brand': 'Ford', 'model': 'Mustang', 'year': 2020, 'color': 'white'}

# clear() method
car.clear()
print(car)      # {}

# delete keyword
del car

# we can loop through dictionary
for x in person:
    print(x) # here we get keys
# name
# age
# country
for x in person:
    print(person[x]) # here we get values
# John
# 36
# Norway

# for values
for x in person.values():
    print(x)
# same as above 
for x in person.keys():
    print(x) # for keys

# for both keys and values --> use items()
for x, y in person.items():
    print(x, y)
# name John
# age 36
# country Norway

# copy dictionaries
myperson = person.copy()
print(myperson)     # {'name': 'John', 'age': 36, 'country': 'Norway'}

# another way to make copy is dict() constructor
myperson = dict(person)
print(myperson)

# nested dictionaries
myfamily = {
    'child1' : {
        'name': "John",
        'year': 2004
    },
    'child2': {
        'name': "Sam",
        'year': 2007
    },
    'child3': {
        'name': "Amber",
        'year': 2011
    }
}
print(myfamily) # {'child1': {'name': 'John', 'year': 2004}, 
# 'child2': {'name': 'Sam', 'year': 2007}, 'child3': {'name': 'Amber', 'year': 2011}}

# or
child1 = {'name': 'John'}
child2 = {'name': 'Sam'}
child3 = {'name': 'Amber'}
myfamily = {"child1": child1, "child2": child2, "child3": child3}
print(myfamily) # {'child1': {'name': 'John'}, 'child2': {'name': 'Sam'}, 'child3': {'name': 'Amber'}}

# access the items
print(myfamily['child2']['name'])  # Sam

# loop through nested dictionaries
for x, obj in myfamily.items():
    print(x)

    for y in obj:
        print(y + ':', obj[y])
# child1
# name: John
# child2
# name: Sam
# child3
# name: Amber


# dictionary methods
# clear(), copy(), fromkeys(), get(), items(), keys(), pop(), popitem(), setdefault(), update(), values()
# proper definition .. see online.......
