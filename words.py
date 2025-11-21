def num_letters(num_rows, num_columns):
    if num_rows == 1:
        return num_columns - 1
    
    if num_rows == 2:
        return 2*num_rows + 2*num_columns - 4 - 2
    
    if num_columns == 2:
        return num_rows
    
    return 2*num_rows + 2*num_columns - 4
assert num_letters(3, 4) == 10
assert num_letters(1, 4) == 3
assert num_letters(2, 5) == 8
assert num_letters(4, 4) == 12
assert num_letters(5, 2) == 5

print("Checking assertions.")

import numpy as np
data = np.loadtxt("loop4.csv", delimiter=",", dtype=str, encoding='utf8')
words = []
rows, columns = data.shape
for r in range(rows):
    for c in range(columns):
        if data[r, c] != "":
            words.append(data[r, c])

print("All letters:", words)

assert len(words) == num_letters(rows, columns)

words2 = []

for r in range(rows):
    for c in range(columns - 1):
        if data[r, c] != "" and data[r, c+1] != "":
            pair = data[r, c] + data[r, c+1]
            words2.append(pair)

print("All 2-letter words:", words2)

            

