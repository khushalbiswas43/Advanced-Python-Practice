# items = ["apple", "banana", "cherry"]
# prices = [0.5, 0.3, 0.2]
#           0     1     2 
# dict_prices = {items[i]: prices[i] for i in range(len(items))} # range(len(items)) -> range(3) -> 0, 1, 2

# print(dict_prices) # {'apple': 0.5, 'banana': 0.3, 'cherry': 0.2}

scores = {"math": 80, "science": 90, "english": 75}

passed = {k: v for k, v in scores.items() if v >= 80} # k = key, v = value for k, v in scores.items() -> math: 80, science: 90, english: 75 if v >= 80 -> math: 80, science: 90

print(passed)  # {'math': 80, 'science': 90}