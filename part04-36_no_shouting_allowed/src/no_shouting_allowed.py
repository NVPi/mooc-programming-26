def no_shouting(a):
    pruned_list = []
    for item in a:
        if item.isupper() == False:
            pruned_list.append(item)
    return pruned_list



if __name__ == "__main__":
    my_list = ['FIRST', 'second', 'THIRD', 'fourth']
    pruned_list = no_shouting(my_list)
    print(pruned_list)