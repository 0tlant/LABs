from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix, selected_sum


def expect_value_error(path):
    try:
        read_matrix(path)
    except ValueError:
        return
    assert False, "Ошибка не обнаружена"


with TemporaryDirectory() as directory:
    folder = Path(directory)

    p_ok = folder / "ok.txt"
    p_ok.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(p_ok) == [[7, -1]]
    assert selected_sum([[7, -1]]) == 7

    p_one = folder / "one.txt"
    p_one.write_text("1 1\n0\n", encoding="utf-8")
    assert read_matrix(p_one) == [[0]]
    assert selected_sum([[0]]) == 0

    p_empty = folder / "empty.txt"
    p_empty.write_text("", encoding="utf-8")
    expect_value_error(p_empty)

    p_zero = folder / "zero.txt"
    p_zero.write_text("0 3\n", encoding="utf-8")
    expect_value_error(p_zero)

    p_short_row = folder / "short_row.txt"
    p_short_row.write_text("1 2\n1\n", encoding="utf-8")
    expect_value_error(p_short_row)

    p_bad_num = folder / "bad_num.txt"
    p_bad_num.write_text("1 2\n1 x\n", encoding="utf-8")
    expect_value_error(p_bad_num)

    p_extra_row = folder / "extra_row.txt"
    p_extra_row.write_text("1 1\n5\n6\n", encoding="utf-8")
    expect_value_error(p_extra_row)

    missing_path = folder / "no_such_file.txt"
    try:
        read_matrix(missing_path)
        assert False, "Ожидался FileNotFoundError"
    except FileNotFoundError:
        pass

    assert selected_sum([[1, -2, 3], [4, 0, -6]]) == 8

print("Все проверки пройдены")