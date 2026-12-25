def times_ten(start_index: int, end_index:int):
    counter = 0
    dictionary = {}
    for i in range(start_index,end_index + 1):
        s = start_index + counter
        dictionary[i] = s * 10
        counter += 1
    return dictionary
    




if __name__ == "__main__":
    d = times_ten(3, 6)
    print(d)