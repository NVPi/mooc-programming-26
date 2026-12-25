def sum_of_positives(my_list):
    n = 0
    l = 0
    while len(my_list) > n:
        i = my_list[n]
        if i > 0:
            l += i
        n += 1
    return l



if __name__ == "__main__":
    my_list = [1, -2, 3, -4, 5]
    result = sum_of_positives(my_list)
    print("The result is", result)