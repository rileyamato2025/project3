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
