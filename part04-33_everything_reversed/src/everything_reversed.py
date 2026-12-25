def everything_reversed(a):
    i = len(a)
    n_list = []
    while i >= 0:
        for item in a:
            item = item[::-1]
            n_list.append(item)
            i -= 1
        return n_list[::-1]
        print(n_list)





if __name__ == "__main__":

    my_list = ["Hi", "there", "example", "one more"]
    new_list = everything_reversed(my_list)
    print(new_list)