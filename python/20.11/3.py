list = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]

while True:
    try:
        a = int(input())

        if a < 1 or a > 7:
            raise IndexError

        print(list[a - 1])

    except ValueError:
        print("Введите номер дня")

    except IndexError:
        print("Нет такого дня")

    finally:
        print("Проверка завершена")