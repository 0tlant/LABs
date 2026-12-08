import csv


def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        raw_text = file.read()

    if raw_text == "":
        raise ValueError("Файл пустой")

    lines = raw_text.splitlines()

    if len(lines) > 0 and lines[-1] == "":
        lines.pop()

    if len(lines) == 0:
        raise ValueError("Нет данных в файле")

    header_parts = lines[0].split()
    if len(header_parts) != 2:
        raise ValueError("Строка 1: ожидаются 2 числа (строки и столбцы)")

    try:
        rows = int(header_parts[0])
        cols = int(header_parts[1])
    except ValueError:
        raise ValueError("Строка 1: размеры должны быть целыми числами")

    if rows <= 0 or cols <= 0:
        raise ValueError("Строка 1: количество строк и столбцов должно быть больше 0")

    data_lines = lines[1:]
    if len(data_lines) != rows:
        raise ValueError(
            f"Ожидалось строк данных: {rows}, получено: {len(data_lines)}"
        )

    matrix = []
    for index, line in enumerate(data_lines, start=2):
        if line.strip() == "":
            raise ValueError(f"Строка {index}: пустая строка недопустима")

        parts = line.split()
        if len(parts) != cols:
            raise ValueError(
                f"Строка {index}: ожидалось чисел: {cols}, получено: {len(parts)}"
            )

        row = []
        for part in parts:
            try:
                row.append(int(part))
            except ValueError:
                raise ValueError(
                    f"Строка {index}: '{part}' не является целым числом"
                )
        matrix.append(row)

    return matrix


def selected_sum(matrix):
    # Вариант 1
    total = 0
    for row in matrix:
        for value in row:
            if value > 0:
                total += value
    return total


def export_to_csv(matrix, csv_path):
    with open(csv_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        for row in matrix:
            writer.writerow(row)