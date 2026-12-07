def func(a, b):
    n = 1
    if a > b:
        a, b = b, a
    for i in range(a, b):
        n *= i
    return n
print(func(7, 3))