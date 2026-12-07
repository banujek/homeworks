def func(num):
    b = str(num)
    c = b[::-1]
    if c == b:
        return "True"
    else:
        return "False"
print(func(123321))