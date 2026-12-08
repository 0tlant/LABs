import json
import socket
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


def fetch_profile(login):
    clean_login = login.strip()
    if not clean_login:
        raise ValueError("Логин не должен быть пустым")

    url = "https://api.github.com/users/" + quote(clean_login, safe="")
    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "python-course-lab11",
        },
    )
    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Ответ не похож на профиль пользователя")
    return data


def load_sample_profile(sample_path):
    with open(sample_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Локальный пример не похож на профиль")
    return data


def print_profile(data):
    print("Логин:", data["login"])
    print("Имя:", data.get("name"))


def main():
    folder = Path(__file__).resolve().parent
    sample_path = folder / "profile_sample.json"
    output_path = folder / "profile.json"

    choice = input("Источник (1 - сеть GitHub, 2 - локальный пример): ").strip()

    try:
        if choice == "2":
            if not sample_path.exists():
                sample_path.write_text(
                    '{"login": "demo", "id": 1, "name": null}',
                    encoding="utf-8",
                )
            data = load_sample_profile(sample_path)
            print("Используются локальные учебные данные:")
        else:
            login = input("Логин GitHub: ")
            data = fetch_profile(login)
            with open(output_path, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=2)

        print_profile(data)

    except HTTPError as error:
        print(f"Сервер вернул HTTP {error.code}")
    except (URLError, TimeoutError, socket.timeout):
        print("Не удалось получить ответ по сети")
    except (ValueError, UnicodeError, json.JSONDecodeError) as error:
        print(f"Ошибка данных: {error}")
    except OSError as error:
        print(f"Ошибка доступа: {error}")


if __name__ == "__main__":
    main()