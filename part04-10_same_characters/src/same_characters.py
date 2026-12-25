def same_chars(x,y,z): 
    x1 = len(x) - 1
    if x1 < y or x1 < z:
        return False
    y1 = x[y]
    z1 = x[z]
    #print(y1)
    #print(z1)
    
    if y1 == z1 :
        return True
    else:
        return False
   






if __name__ == "__main__":
    print(same_chars("abc", 0, 3))