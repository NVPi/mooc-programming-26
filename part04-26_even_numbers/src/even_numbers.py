def even_numbers(my_list):
    n = 0
    l = []
    while len(my_list) > n:
        i = my_list[n]
        if i % 2 == 0:
            l.append(i)
        n += 1
    return l



if __name__ == "__main__":
    my_list = [1, 2, 3, 4, 5]
    new_list = even_numbers(my_list)
    print("original", my_list)
    print("new", new_list)