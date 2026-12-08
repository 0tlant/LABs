import json
from pathlib import Path
from analysis import completion_counts, select_tasks, top_users, validate_todos


def read_positive_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Введите целое число")
            continue
        if value <= 0:
            print("Число должно быть больше нуля")
            continue
        return value


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    todos_path = base_dir / "todos.json"
    leaders_path = base_dir / "leaders.json"
    selected_path = base_dir / "selected.json"

    try:
        with open(todos_path, "r", encoding="utf-8") as file:
            todos = json.load(file)

        validate_todos(todos)

        counts = completion_counts(todos)
        leaders = top_users(counts)
        leader_set = set(leaders)
        leader_tasks = [
            task for task in todos
            if task["userId"] in leader_set and task["completed"]
        ]

        user_id = read_positive_int("Введите user_id: ")
        chosen_tasks = select_tasks(todos, user_id)

        with open(leaders_path, "w", encoding="utf-8") as file:
            json.dump(leader_tasks, file, ensure_ascii=False, indent=2)

        with open(selected_path, "w", encoding="utf-8") as file:
            json.dump(chosen_tasks, file, ensure_ascii=False, indent=2)

        print("Выполнено задач по пользователям:", counts)
        print("Лидеры:", leaders)
        print("ID задач лидеров:", [t["id"] for t in leader_tasks])
        print("ID выбранных задач:", [t["id"] for t in chosen_tasks])

    except FileNotFoundError:
        print("Файл todos.json не найден")
    except UnicodeError:
        print("Ошибка кодировки файла (нужен UTF-8)")
    except json.JSONDecodeError as err:
        print("Некорректный JSON:", err)
    except ValueError as err:
        print("Ошибка структуры данных:", err)
    except OSError as err:
        print("Ошибка работы с файлом:", err)