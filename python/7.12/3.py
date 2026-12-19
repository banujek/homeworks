def func(a, b, c):
    if c == "horizontally":
        for i in range(a):
            print(b, end="")
    elif c == "vertically":
        for j in range(a):
            print(b)

func(9, "0", "horizontally")
