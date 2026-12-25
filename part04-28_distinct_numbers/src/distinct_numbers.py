def distinct_numbers(a):
    n = 0
    list1 = []
    i = []
    sorted_list = []
    while len(a) > n :
        i = a[n]
        if i not in list1:
            list1.append(i)
        n += 1
    sorted_list = sorted(list1)
    return sorted_list







if __name__ == "__main__":
    my_list = [3, 2, 2, 1, 3, 3, 1]
    print(distinct_numbers(my_list)) # [1, 2, 3]