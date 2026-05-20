# pairs = [(x, y) for x in [1, 2] for y in [3, 4]] # (1, 3), (1, 4), (2, 3), (2, 4)

# normal way to create pairs
pairs = []
for x in [1, 2]:
  for y in [3, 4]:
    pairs.append((x, y))

print(pairs) # [(1, 3), (1, 4), (2, 3), (2, 4)]