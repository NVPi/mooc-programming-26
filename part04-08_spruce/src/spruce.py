def spruce(x):
    print("a spruce!")
    counter = 1
    m3 = 1
    m = x * 2 - 1
    m1 = m // 2

  
        
    while x >= counter :       
        print(f"{' ' * m1}{'*' * m3}")
        counter +=  1
        m3 += 2
        m -= 1
        m1 -= 1
        if counter > x :
            print(f"{' ' * (x - 1)}{'*' * 1}")

        







# You can test your function by calling it within the following block
if __name__ == "__main__":
    spruce(5)