a = input()
list = []
list1 = []

for i in a:
    list.append(i)
    list1.append(i)
list1.reverse()

for i in list1: 
    if i == " ":
        list1.remove(i)

for i in list:
    if i == " ":
        list.remove(i)

if list1 == list:
    print("Да, это палиндром")
else:
    print("нет, это не полиндром")