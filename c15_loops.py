# python has two primitive loop commands:
# while loops and for loops

# while loop
# as long as the condition is true

i = 1
while i < 6:
    print(i)
    i += 1      # counter is necessary otherwise the loop will execute infinite times
# 1
# 2
# 3
# 4
# 5

# break statement -> we can stop the loop even if the while condition is true:

i = 1
while i < 6:
    print(i)
    if i == 3:
        break
    i += 1
# 1
# 2
# 3

# continue statement -> we can stop the current iteration, and continue with the next.

i = 0
while i < 6:
    i += 1
    if i == 3:
        continue
    print(i)
# 1
# 2
# 4
# 5
# 6

# else statement -> we can run a block of code once when the condition no longer is true.
i = 1
while i < 6:
    print(i)
    i += 1
else:
    print('i is no longer less than 6')
# 1
# 2
# 3
# 4
# 5
# i is no longer less than 6


# for loop
# for iterating over a sequence. (list, tuple, dict, set or string)... and normally
# works as iterator method as found in oop languages

fruits = ['apple', 'banana', 'orange']
for x in fruits:
    print(x)
# apple
# banana
# orange

for x in 'banana':
    print(x)
# b
# a
# n
# a
# n
# a

# break statement
for x in fruits:
    print(x)
    if x == 'banana':
        break
# apple
# banana

for x in fruits:
    if x == 'banana':
        break
    print(x)
# apple

# continue statement
for x in fruits:
    if x == 'banana':
        continue
    print(x)
# apple
# orange

# range() function
for x in range(6):
    print(x)
# 0         # defults starts with 0
# 1
# 2
# 3
# 4
# 5

for x in range(2, 4):
    print(x)
# 2
# 3

# range() function defaults to increment the sequence by 1, however we can give the specific value
for x in range(2, 30, 3):
    print(x, end=" ")
# 2 5 8 11 14 17 20 23 26 29
print() # for new line

# else in for loop
for x in range(6):
    print(x, end=" ")
else:
    print('\nFinally finished')
# 0 1 2 3 4 5
# Finally finished

for x in range(6):
    if x == 3: break
    print(x)
else:
    print('Finally finished!')
# 0     # if the loop breaks, the else block is not executed.
# 1
# 2

# nested loops
numbers = [1, 2, 3]
fruits = ['apple', 'orange', 'mango']

for x in numbers:
    for y in fruits:
        print(x, y)
# 1 apple
# 1 orange
# 1 mango
# 2 apple
# 2 orange
# 2 mango
# 3 apple
# 3 orange
# 3 mango

# pass statement
for x in [0, 1, 2]:
    pass
    