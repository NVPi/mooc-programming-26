# Write your solution here
def first_word(sentence):
    x = sentence.find(" ")
    return sentence[0:x]


def second_word(sentence):
    x = first_word(sentence)
    x = sentence[len(x) + 1:len(sentence)]
    y = x.find(" ")
    if y == - 1:
        y = len(x)
    x1 = x[0:y]
    return x1


def last_word(sentence):

    index = sentence.find(" ")
    
    while index != -1:
        
        last1 = index
        index = sentence.find(" ", index + 1)
        
    return sentence[last1 + 1:]


# You can test your function by calling it within the following block
if __name__ == "__main__":
    sentence = "once upon a time there was a programmer"
    print(first_word(sentence))
    print(second_word(sentence))
    print(last_word(sentence))