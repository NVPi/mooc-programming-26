def all_the_longest(a):
    new_list = []
    n = 0
    best = ""
    while n < len(a):
        for item in a:
            if len(item) >= len(best):
                best = item
        if best in new_list:
            continue
        if n > len(a):
            break
        else:
            new_list.append(best)
            a.remove(best)
        n += 1
    return(new_list)
    #print(a)






if __name__ == "__main__":
    my_list = ['Seymour', 'Susan', 'Steve']

    result = all_the_longest(my_list)
    print(result) # ['dorothy', 'richard']