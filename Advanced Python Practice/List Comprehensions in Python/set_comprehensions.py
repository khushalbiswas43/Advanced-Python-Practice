values = [1, 2, 2, 3, 3, 4]

unique_squares = {v * v for v in values}# 1 * 1, 2 * 2, 2 * 2, 3 * 3, 3 * 3, 4 * 4 -> {1, 4, 9, 16} (sets automatically remove duplicates)

print(unique_squares) # {1, 4, 9, 16}