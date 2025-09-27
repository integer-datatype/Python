# 'hello' is the same as "hello"

print('This is string statement.')

# quotes inside quotes
print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')

# '' or "" are same
a = "hello"
print(a) # hello

# ''' or """ are same
a = """Hello there!
How are you?
What is your name?
"""
print(a)
# Hello there!
# How are you?
# What is your name?


# strings are arrays
a = "Hello, World"
print(a[1]) # e -> because index starts with 0

# for x in 'banana':
#     print(x, end=" ")   # b a n a n a

print(len(a))   # 12


# 'in' and 'not in' keyword
txt = "The best things in life are free!"
print('free' in txt)    # True -> because 'free' word is present in the string, if not it will return False.

if 'free' in txt:
    print("yes")        # yes

print('expensive' not in txt)   # True


# slicing
b = "Hello, World!"
print(b[3:5])       # lo -> index starts from 0 and we are asking index 3 to 4 , 5 is excluded..
print(b[: 5])       # Hello -> from the start, if no number is given
print(b[2: ])       # llo, World! -> till the end because no number given in the second place
print(b[-5: -2])    # orl -> negative number index starts from backwords -1 is the last character in string


# built-in methods
a = 'Hello, World!'
print(a.upper())    # HELLO, WORLD!
print(a.lower())    # hello, world!
print(a.strip())    # Hello, World! -> removes whitespaces from left and right...
print(a.replace("H", 'J')) # Jello, World! -> changes the word or sentence in string. (old value, new value)
print(a.split(',')) # ['Hello', ' World!'] -> returns list splits based on comma, you can type space or anything for separation.
# see online .... there are many string methods...
# the above creat a copy of changes, these does not change the original value...


# String concatenation
a = "hello "
b = 'world'
c = a + b
print(c)               # hello world
print(a + "  -  " + b) # hello   -  world


# Format strings
age = 36
name = "John"
txt = f"My name is {name}, I am {age}"
print(txt)      # My name is John, I am 36

price = 23.23423423
print(f"The price is {price:.2f} dollars") # The price is 23.23 dollars -> .2f is 2 decimals after the number.


# Escape Characters
# \', \" --> for quotes
# \n ---> new line
# \r ---> carriage return
# \t ---> tab
# and many more --- see online....

txt = "We are learning: \t \'Python\' Programming language"
print(txt) # We are learning:         'Python' Programming language


# see string methods online ......

