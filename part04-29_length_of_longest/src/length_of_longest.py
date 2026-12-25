def length_of_longest(a):
    longest = ""
    for item in a :
        if len(item) > len(longest):
            longest = item
    return len(longest)



















if __name__ == "__main__":
    my_list = ["first", "second", "fourth", "eleventh"]

    result = length_of_longest(my_list)
    print(result)