def word_counts(text):
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if word != "":
            counts[word] = counts.get(word, 0) + 1
    return counts


def print_word_counts(counts):
    for word in sorted(counts):
        print(word, counts[word])


def common_topics(first, second):
    return sorted(set(first) & set(second))


def all_topics(first, second):
    return sorted(set(first) | set(second))


def demo_record_and_pair():
    record = {"title": "Основы", "hours": 2}
    record["hours"] = 4
    record["completed"] = False

    pair = (record["title"], record["hours"])
    title, hours = pair
    print("Пара:", title, hours)


def totals_by_category(records):
    totals = {}
    for item in records:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0) + item["amount"]
    return totals


def titles_in_category(records, category):
    result = []
    for item in records:
        if item["category"] == category:
            result.append(item["title"])
    return result


def sorted_category_totals(records):
    totals = totals_by_category(records)
    pairs = list(totals.items())
    return sorted(pairs, key=lambda x: (-x[1], x[0]))


def get_my_records():
    # вариант 1
    return [
        {"title": "Урок 1", "category": "база", "amount": 2},
        {"title": "Урок 2", "category": "практика", "amount": 3},
        {"title": "Урок 3", "category": "база", "amount": 1},
        {"title": "Урок 4", "category": "практика", "amount": 4},
        {"title": "Урок 5", "category": "проект", "amount": 5},
    ]


if __name__ == "__main__":
    wc = word_counts("Python, python! SQL")
    print_word_counts(wc)

    print("Общие:", common_topics(["python", "sql", "python"], ["sql", "git"]))
    print("Все:", all_topics(["python", "sql", "python"], ["sql", "git"]))

    demo_record_and_pair()

    my_records = get_my_records()
    summary = totals_by_category(my_records)
    for cat in sorted(summary):
        print(cat, summary[cat])

    user_cat = input("Какую категорию найти? ")
    print(titles_in_category(my_records, user_cat))