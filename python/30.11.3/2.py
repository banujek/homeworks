def func(a):
    list = []
    for i in a:
        list.append(i)
    for i in list:
        if i == " ":
            list.remove(i)
    list.remove(" ")
    list.sort()
    print(*list)
func("2 3  4 5 6 5 6 4 4")
