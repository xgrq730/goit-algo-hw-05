import sys
from collections import Counter


def parse_log_line(line: str) -> dict:
    # дата время уровень и остальное сообщение
    date, time, level, message = line.strip().split(" ", 3)
    return {"date": date, "time": time, "level": level.upper(), "message": message}


def load_logs(file_path: str) -> list:
    logs = []
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue
            try:
                logs.append(parse_log_line(line))
            except ValueError:
                # кривую строку просто скипаем
                print(f"Пропущено некоректний рядок: {line.strip()}")
    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    return list(filter(lambda log: log["level"] == level.upper(), logs))


def count_logs_by_level(logs: list) -> dict:
    return dict(Counter(log["level"] for log in logs))


def display_log_counts(counts: dict):
    print(f"{'Рівень логування':<17}| Кількість")
    print(f"{'-' * 17}|{'-' * 10}")
    for level, count in sorted(counts.items(), key=lambda item: item[1], reverse=True):
        print(f"{level:<17}| {count}")


def main():
    if len(sys.argv) < 2:
        print("Використання: python task3.py <шлях до лог-файлу> [рівень]")
        return

    try:
        logs = load_logs(sys.argv[1])
    except FileNotFoundError:
        print(f"Файл не знайдено: {sys.argv[1]}")
        return
    except OSError as error:
        print(f"Помилка читання файлу: {error}")
        return

    display_log_counts(count_logs_by_level(logs))

    # если дали уровень то печатаем детали
    if len(sys.argv) > 2:
        level = sys.argv[2].upper()
        print(f"\nДеталі логів для рівня '{level}':")
        for log in filter_logs_by_level(logs, level):
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()
