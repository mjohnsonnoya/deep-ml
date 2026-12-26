def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    nrows = len(a)
    ncols = len(a[0])

    if ncols != len(b): return -1
    c = []
    for row in range(nrows):
        total = 0
        for col in range(ncols):
            total += a[row][col] * b[col]

        c.append(total)
    
    return c

    