def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    nrows = len(matrix)
    ncols = len(matrix[0])

    means = []
    if mode == 'column':
        for col in range(ncols):
            total = 0
            for row in range(nrows):
                total += matrix[row][col]
            means.append(total/nrows)
    
    if mode == 'row':
        for row in range(nrows):
            total = 0
            for col in range(ncols):
                total += matrix[row][col]
            means.append(total/ncols)

    return means
            
