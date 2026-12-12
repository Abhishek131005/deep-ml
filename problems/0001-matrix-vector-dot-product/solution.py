def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    ROWS = len(a)
    COLS = len(a[0])
    size = len(b)

    if COLS != size:
        return -1
    
    result = []

    for r in range(ROWS):
        total = 0
        for c in range(COLS):
            total += a[r][c] * b[c]
        result.append(total)
    return result