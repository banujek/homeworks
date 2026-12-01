try:
    a = int(input())
    b = int(input())

    print(a / b)
except ZeroDivisionError:
    print("На ноль делить нельзя")
except ValueError:
    print("Нужно ввести два целых числа")