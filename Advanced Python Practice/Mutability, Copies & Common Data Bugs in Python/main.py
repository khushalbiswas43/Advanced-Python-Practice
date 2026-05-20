# a = [1, 2, 3, 4]

# b = a # b points to the same list as a

# b[1] = 666

# print(a) # [1, 666, 3, 4]

# a = [1, 2, 3, 4]

# b = a.copy() # b is a new list that is a copy of a

# b[1] = 666

# print(a) # [1, 2, 3, 4]
# print(b) # [1, 666, 3, 4]

# def add_item(items):
#     items.append(10)

# data = [1, 2, 3]

# add_item(data)

# print(data) # [1, 2, 3, 10]

def add_item(items):
    items.append(10)

data = [1, 2, 3]

add_item(data.copy())

print(data) # [1, 2, 3]