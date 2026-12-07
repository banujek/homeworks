def func(a, b, c):
    if c == True:
        for j in range(a):
            for i in range(a):
                print(b, end="")
            print()
    elif c == False:
        for j in range(a):
            for i in range(a):
                if j == 0 or j == a - 1 or i == 0 or i == a - 1:
                    print(b, end="")
                else:
                    print(" ", end="")
            print()

func(9, "0", False)
