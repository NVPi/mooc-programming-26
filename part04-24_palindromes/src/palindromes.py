def palindromes(word: str):
    n = []
    c = len(word)
    for i in (word):
        c -= 1
        a1 = word[c]  
        n.append(a1)
    n1 = "".join(n)
 
            
    if word == n1:
        print(f"{word} is a palindrome!")
        return True
        
    else :
        print("that wasn't a palindrome")
        return False
        
def main():
    while True:
        word = input("Please type in a palindrome: ")
        if palindromes(word) == True:
            break

main()




