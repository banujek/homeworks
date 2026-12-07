count = 0
for i in range(100, 1000):
    c = str(i)
    if (c[0] == c[1] or c[0] == c[2] or c[1] == c[2]) and not (c[0] == c[1] == c[2]):
        count += 1
print(count)
