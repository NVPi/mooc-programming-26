my_list = []
print(f"The list is now {my_list}")
count = 0
while True:
    e = input("a(d)d, (r)emove or e(x)it: ")
    if e == "d":
        my_list.append(count + 1)
        print(f"The list is now {my_list}")
        count += 1
    if e == "r":
        my_list.pop(count - 1)
        print(f"The list is now {my_list}")
        count -= 1
    if e =="x":
        break
print("Bye!")