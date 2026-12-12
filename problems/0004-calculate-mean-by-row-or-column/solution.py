def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    result = []

    if mode == 'column':
        for c in range(len(matrix[0])):
            total = 0
            for r in range(len(matrix)):
                total += matrix[r][c]
            result.append(total/len(matrix))

    else:
        for r in range(len(matrix)):
            total = 0
            for c in range(len(matrix[0])):
                total += matrix[r][c]
            result.append(total/len(matrix[0]))
    
    return result
