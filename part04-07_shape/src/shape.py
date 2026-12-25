def line(x,y):
    word = ""
    index = 0
    limit = x
    while len(word) < x and y !="":
        word = word + y[0]
        if word == x:
            print(word)
    if y =="":
        while len(word) < x :
            y = "*"                                    
            word = word + y[0]
            if word == x:
                print(word)
    print(word[0:x])

def triangle(x,y):
    number = 1
    while number <= x:
        line(number, y)
        number += 1


def shape(x,y,z,p):
    triangle(x,y)
    while z > 0:
        line(x,p)
        z -= 1







if __name__ == "__main__":
    shape(5, "x", 2, "o")