accounts = {
    "roma_k": {"name": "Роман", "pin": "4821", "marks": [11, 8, 4, 10, 12, 3]},
    "sofia_m": {"name": "Софія", "pin": "9034", "marks": [6, 7, 9, 8, 5]},
    "denys_p": {"name": "Денис", "pin": "1579", "marks": [2, 3, 5, 4, 6, 1]},
    "anna_v":  {"name": "Анна", "pin": "7310", "marks": [12, 10, 11, 9, 12]}
}


def count_marks(marks: list[int]) -> tuple[int, int]:
    good = 0
    bad = 0
    for m in marks:
        if 5 <= m <= 12:
            good += 1
        elif 1 <= m <= 4:
            bad += 1
    return good, bad


def show_report(user: dict) -> None:
    marks = user["marks"]
    good, bad = count_marks(marks)
    avg = sum(marks) / len(marks) if marks else 0

    print(f"\nВітаємо, {user['name']}!")
    print("Усі оцінки:", marks)
    print(f"Задовільних оцінок (5-12): {good}")
    print(f"Незадовільних оцінок (1-4): {bad}")
    print(f"Середній бал: {avg:.2f}")


login = input("Введіть логін: ").strip()
pin = input("Введіть пароль: ").strip()

if login in accounts and accounts[login]["pin"] == pin:
    show_report(accounts[login])
else:
    print("\nНевірний логін або пароль.")