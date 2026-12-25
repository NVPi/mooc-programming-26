my_list=[1,2,3,4,5]
#print(my_list)
while True:
    index = int(input("What index "))
    if index == -1:
        break
    new_value = int(input("New value "))
    my_list[index] = new_value
    print(my_list)