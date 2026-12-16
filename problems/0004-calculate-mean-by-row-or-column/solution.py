def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    nrows = len(matrix)
    ncols = len(matrix[0])
    means = []
    if mode == 'column':
        for c in range(ncols):
            total = 0
            for r in range(nrows):
                total += matrix[r][c]
            means.append(total / nrows)
    
    if mode == 'row':
        for r in range(nrows):
            total = 0
            for c in range(ncols):
                total += matrix[r][c]
            means.append(total / ncols)

    return means
