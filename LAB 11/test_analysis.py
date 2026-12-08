import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analysis import completion_counts, select_tasks, top_users, validate_todos

sample_todos = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]


def expect_value_error(bad_data):
    try:
        validate_todos(bad_data)
    except ValueError:
        return
    assert False, "Ожидался ValueError"


assert validate_todos(sample_todos) is True
assert completion_counts(sample_todos) == {5: 2, 10: 2}
assert top_users({5: 2, 10: 2}) == [5, 10]
assert top_users({5: 3, 10: 1}) == [5]

assert completion_counts([]) == {}
assert top_users({}) == []
assert top_users({1: 0, 2: 0}) == []

# Вариант 1
chosen = select_tasks(sample_todos, 5)
assert [t["id"] for t in chosen] == [1, 2, 5]
assert select_tasks(sample_todos, 999) == []
assert select_tasks([], 5) == []

expect_value_error({"id": 1})
expect_value_error([
    {"id": 1, "userId": 5, "title": "А", "completed": True},
    {"id": 1, "userId": 5, "title": "Б", "completed": False},
])
expect_value_error([{"id": 1, "title": "А", "completed": True}])
expect_value_error([{"id": 1, "userId": 5, "title": "А", "completed": "false"}])
expect_value_error([{"id": True, "userId": 5, "title": "А", "completed": True}])

with TemporaryDirectory() as tmp:
    p = Path(tmp) / "out.json"
    p.write_text(json.dumps(chosen, ensure_ascii=False), encoding="utf-8")
    loaded = json.loads(p.read_text(encoding="utf-8"))
    assert loaded == chosen

print("ОК")