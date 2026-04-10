def reverseMatrix(matrix: list[list[int]]) -> list[list[int]]:
    for row in matrix:
        row.reverse()
    matrix.reverse()
    return [matrix]
