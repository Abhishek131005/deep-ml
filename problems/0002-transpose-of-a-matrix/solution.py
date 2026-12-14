def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here
    ROWS = len(a)
    COLS = len(a[0])

    b = [[0] * ROWS for _ in range(COLS)]

    for r in range(ROWS):
        for c in range(COLS):
            b[c][r] = a[r][c]
    return b