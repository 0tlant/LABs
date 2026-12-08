from pathlib import Path
from files_lab import export_to_csv, read_matrix, selected_sum
from table import column_sums, row_sums


def read_positive_integer():
    while True:
        raw = input("Введите целое число больше 0: ")
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: нужно ввести целое число")
            continue

        if value <= 0:
            print("Ошибка: число должно быть больше нуля")
            continue

        return value


if __name__ == "__main__":
    size_check = read_positive_integer()
    print("Принято число:", size_check)

    base_dir = Path(__file__).resolve().parent
    matrix_path = base_dir / "matrix.txt"
    report_path = base_dir / "report.txt"
    csv_path = base_dir / "matrix.csv"

    try:
        matrix = read_matrix(matrix_path)
        r_sums = row_sums(matrix)
        c_sums = column_sums(matrix)
        var_sum = selected_sum(matrix)

        report_text = (
            f"Суммы строк: {' '.join(str(x) for x in r_sums)}\n"
            f"Суммы столбцов: {' '.join(str(x) for x in c_sums)}\n"
            f"Результат варианта: {var_sum}\n"
        )

        with open(report_path, "w", encoding="utf-8") as out:
            out.write(report_text)

        export_to_csv(matrix, csv_path)
        print("Отчёт успешно сохранён в report.txt")

    except FileNotFoundError:
        print("Ошибка: файл matrix.txt не найден")
    except UnicodeError:
        print("Ошибка: неверная кодировка файла (ожидается UTF-8)")
    except ValueError as err:
        print("Ошибка формата данных:", err)
    except OSError as err:
        print("Ошибка работы с файлом:", err)