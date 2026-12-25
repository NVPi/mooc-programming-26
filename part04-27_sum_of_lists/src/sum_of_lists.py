def list_sum(a,b):
    n = 0
    la = []
    list = []
    while len(a) > n:
        la = a[n] + b[n]
        list.append(la)
        n += 1
    print(list)
    return list




if __name__ == "__main__":
    a = [1, 2, 3]
    b = [7, 8, 9]
    print(list_sum(a, b)) # [8, 10, 12]

    


#a = [1, 2, 3]
#b = [7, 8, 9]
#print(list_sum(a, b)) # [8, 10, 12]