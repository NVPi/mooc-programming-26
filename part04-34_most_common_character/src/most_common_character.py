def most_common_character(a):
    n = 0
    highest = 0
    st = ""
    for item in a:
        i = a[n]
        n += 1
        c = a.count(i)
        if c > highest:
            highest = c
            st = i
    return st
    #print(highest)
        



if __name__ == "__main__":

    first_string = "aaaa bbb ccc ddddd bbb"
    print(most_common_character(first_string))

    second_string = "exemplaryelementary"
    print(most_common_character(second_string))