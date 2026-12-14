import numpy as np

def matrixmul(
    a: list[list[int | float]], b: list[list[int | float]]
) -> list[list[int | float]] | int:
    # Check if matrices are empty or if inner dimensions do not match
    if not a or not b or len(a[0]) != len(b):
        return -1

    return np.matmul(a, b).tolist()