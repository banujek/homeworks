def func(a):
    a = str(a)
    ls = []
    for i in a:
        ls.append(i)
    if (int(ls[0]) + int(ls[1]) + int(ls[2])) == (int(ls[3]) + int(ls[4]) + int(ls[5])):
        return True
    else:
        return False
        
print(func(123420))
