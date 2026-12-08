from table import column_sums, diagonal_pattern, row_sums, transform

rows = int(input("Количество строк: "))
columns = int(input("Количество столбцов: "))

matrix = []
for _ in range(rows):
    row = [int(x) for x in input("Введите числа строки через пробел: ").split()]
    while len(row) != columns:
        print("Нужно ввести ровно", columns, "чисел")
        row = [int(x) for x in input("Повторите ввод строки: ").split()]
    matrix.append(row)

print("Суммы строк:", row_sums(matrix))
print("Суммы столбцов:", column_sums(matrix))

size = int(input("Размер узора (число >= 1): "))
pattern = diagonal_pattern(size)
for row in pattern:
    print(*row)

changed = transform(matrix)
print("Исходная таблица:")
for row in matrix:
    print(*row)

print("Новая таблица:")
for row in changed:
    print(*row)