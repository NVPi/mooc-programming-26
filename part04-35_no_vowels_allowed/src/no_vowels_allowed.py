def no_vowels(a):
    vowels = ["a","e","i","o","u"]
    n = 0
    new = a
    while n < len(vowels):
        for item in new:
            i = vowels[n]
            if i == item:
                new = new.replace((i), "")
                #new = new1
                #new1 = new1.replace(" ", "")
        n += 1
    return new
    
    



if __name__ == "__main__":

    my_string = "this is a longer sentence"
    print(no_vowels(my_string))