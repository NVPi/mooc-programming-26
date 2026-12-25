def longest_series_of_neighbours(a):
    n = 0
    l = 1
    t = 0
    best = 0
    longst = 1
    for n in range(len(a)-1):
        if a[n] - a[n + 1] in [1 , -1]:
            l += 1
            n += 1
            longst = l
           
        else:
            longst = l
            l = 1
            n += 1
        if longst > best:
            best = longst
              
    return best
    print(best)
    







if __name__ == "__main__":
    my_list = [1, 3, 5, 7, 10, 11, 14, 15, 19, 20, 21, 22, 23, 24, 25]
    print(longest_series_of_neighbours(my_list))

    