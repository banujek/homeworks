sl = {"a": 10, "b": 25, "c": 7}
maxx = max(sl.values())
for k, v in sl.items():
    if v == maxx:
        print(k)