from homework import Homework

homeworks = []


def add_homework():
    hw_id = input("Тапсырма ID: ")
    if any(h.hw_id == hw_id for h in homeworks):
        print("Бұл ID бұрыннан бар!")
        return

    title = input("Тапсырма тақырыбы: ")
    subject = input("Пән атауы: ")
    deadline = input("Тапсыру мерзімі (мысалы, 2026-12-10): ")
    status = input("Күйі (Орындалған / Орындалмаған): ").strip().capitalize()

    if status not in ("Орындалған", "Орындалмаған"):
        print("Күйі тек 'Орындалған' немесе 'Орындалмаған' болуы керек!")
        return

    hw = Homework(hw_id, title, subject, deadline, status)
    homeworks.append(hw)
    print("Үй тапсырмасы сәтті қосылды!")


def show_homeworks():
    if not homeworks:
        print("Үй тапсырмаларының тізімі бос!")
        return
    for hw in homeworks:
        print(hw.display())


def search_homework():
    hw_id = input("Ізделетін тапсырманың ID-ін енгізіңіз: ")
    for hw in homeworks:
        if hw.hw_id == hw_id:
            print(hw.display())
            return
    print("Тапсырма табылмады!")


def show_stats():
    total = len(homeworks)
    if total == 0:
        print("Статистика шығару үшін тапсырмалар жоқ!")
        return
    completed = sum(1 for h in homeworks if h.status == "Орындалған")
    percent = (completed / total) * 100
    print(f"Барлық тапсырма: {total} | Орындалған: {completed} ({percent:.1f}%)")


def menu():
    while True:
        print("\n===== ҮЙ ТАПСЫРМАЛАРЫН БАҚЫЛАУ ЖҮЙЕСІ =====")
        print("1. Тапсырма қосу")
        print("2. Барлық тапсырмаларды көрсету")
        print("3. ID бойынша іздеу")
        print("4. Орындалу статистикасы")
        print("0. Шығу")

        choice = input("Таңдауыңызды енгізіңіз: ")

        if choice == "1":
            add_homework()
        elif choice == "2":
            show_homeworks()
        elif choice == "3":
            search_homework()
        elif choice == "4":
            show_stats()
        elif choice == "0":
            print("Бағдарлама аяқталды.")
            break
        else:
            print("Қате таңдау! Қайта енгізіңіз.")


if __name__ == "__main__":
    menu()
# Search output handling improved
