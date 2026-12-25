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

def square(size, character):
    number = size
    while number > 0:
        line(size, character)
        number -= 1

# You can test your function by calling it within the following block
if __name__ == "__main__":
    square(5, "x")