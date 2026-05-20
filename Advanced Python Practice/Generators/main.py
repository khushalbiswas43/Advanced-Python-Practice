def complex_calculation(i):
    # Some complex calculation here
    return i * i

def get_numbers():
    for i in range(5):
        # yield i # This will return a generator object that can be iterated over
        yield complex_calculation(i) 

for i in get_numbers():
    print(i)        

a = get_numbers()
# print(a, type(a))
print(next(a))    
print(next(a))    
print(next(a))    
print(next(a))    
print(next(a))    
print(next(a))    
print(next(a))    
print(next(a))    
print(next(a))    