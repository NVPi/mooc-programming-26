i = int(input("Please give prossitive integer :"))

for i in range(-i, i+1):
    if i == 0 :
        continue
    print(i)
    i += 1
