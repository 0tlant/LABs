def row_sums(matrix):
    if matrix == []:
        return []
    result = []
    for row in matrix:
        total = 0
        for value in row:
            total += value
        result.append(total)
    return result


def column_sums(matrix):
    if matrix == []:
        return []
    cols = len(matrix[0])
    result = []
    for col in range(cols):
        total = 0
        for row in matrix:
            total += row[col]
        result.append(total)
    return result


def diagonal_pattern(size):
    grid = []
    for row in range(size):
        line = []
        for col in range(size):
            if row == col:
                line.append(0)
            elif row < col:
                line.append(1)
            else:
                line.append(2)
        grid.append(line)
    return grid


def transform(matrix):
    # Вариант 1
    if matrix == []:
        return []
    new_matrix = []
    for row in matrix:
        new_row = []
        for value in row:
            if value < 0:
                new_row.append(0)
            else:
                new_row.append(value)
        new_matrix.append(new_row)
    return new_matrix