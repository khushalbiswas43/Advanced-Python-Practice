# a = 78 # integer is not iterable
# for i in a:
#   print(i) # TypeError: 'int' object is not iterable

# a = "78" # string is iterable
# for i in a:
#   print(i) # 7 \n 8

# for x in [1, 2, 3]: # list is iterable
#     print(x) # 1 \n 2 \n 3

# record = {"name": "Ali", "age": 20} # dictionary is iterable, but it iterates over keys by default

# for key in record:
#     print(key) # name \n age