def mean(my_list: list):
    n = sum(my_list)
    m = n / len(my_list)
    return m





# You can test your function by calling it within the following block
if __name__ == "__main__":
    my_list = [1, 2, 3]
    result = mean(my_list)
    print(result)