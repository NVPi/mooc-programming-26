words = []
counter = 0
while True:
    counter += 1
    word = input("Word: ")
   
    if word in words:
        print(f"You typed in {counter - 1} different words")
        break
    words.append(word)
    #print(words)
    #print(word)