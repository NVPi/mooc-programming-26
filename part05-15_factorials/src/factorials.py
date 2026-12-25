def factorials(n :int):
    dict = {}
    f = 1
    for i in range(1 , n + 1 ):
        f = f * i
        dict [i] = f
        
    
    return dict





if __name__ == "__main__":
    k = factorials(5)

