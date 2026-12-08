def validate_todos(data):
    if type(data) is not list:
        raise ValueError("Корневой элемент должен быть списком")

    seen_ids = set()
    for index, item in enumerate(data):
        if type(item) is not dict:
            raise ValueError(f"Элемент {index} должен быть словарём")

        for field in ("id", "userId", "title", "completed"):
            if field not in item:
                raise ValueError(f"Элемент {index}: отсутствует поле {field}")

        task_id = item["id"]
        user_id = item["userId"]
        title = item["title"]
        completed = item["completed"]

        if type(task_id) is not int or task_id <= 0:
            raise ValueError(f"Элемент {index}: id должен быть положительным целым числом")
        if task_id in seen_ids:
            raise ValueError(f"Элемент {index}: повторяющийся id={task_id}")
        seen_ids.add(task_id)

        if type(user_id) is not int or user_id <= 0:
            raise ValueError(f"Элемент {index}: userId должен быть положительным целым числом")

        if type(title) is not str or title.strip() == "":
            raise ValueError(f"Элемент {index}: title должен быть непустой строкой")

        if type(completed) is not bool:
            raise ValueError(f"Элемент {index}: completed должен быть логическим значением")

    return True


def completion_counts(todos):
    counts = {}
    for item in todos:
        user_id = item["userId"]
        if user_id not in counts:
            counts[user_id] = 0
        if item["completed"]:
            counts[user_id] += 1
    return counts


def top_users(counts):
    if not counts:
        return []
    max_done = max(counts.values())
    if max_done <= 0:
        return []
    leaders = [user_id for user_id, done in counts.items() if done == max_done]
    return sorted(leaders)


def select_tasks(todos, user_id, parameter=None):
    # Вариант 1
    result = []
    for item in todos:
        if item["userId"] == user_id:
            result.append(item)
    return result