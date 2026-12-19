import random
def randomm(a, b):
    return random.randint(a, b)
def randomlist(a):
    listt = [random.randint(1, 100) for i in range(a)]
    return listt
def randonmitem(a):
    random.shuffle(a)
    return a