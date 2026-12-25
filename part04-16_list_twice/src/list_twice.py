my_list = []

while True :
    new_item = int(input("New item: "))
    if new_item == 0 :
        my_list.append(new_item)
        sorted_my_list = sorted(my_list)
        print("Bye!")
        break
        
    my_list.append(new_item)
    sorted_my_list = sorted(my_list)
    print(f"The list now: {my_list}")
    print(f"The list in order: {sorted_my_list}")