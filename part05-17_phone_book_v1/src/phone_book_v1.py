
#print("1 Search")
#print("2 Add")
#print("3 Quit")



phone_book = {
    }
   
    

while True:
    choice = int(input("command(1 search, 2 add, 3 quit): "))
    if choice == 1:
        name = input("name: ")
        if name in phone_book:
            print(phone_book[name])
        else:
            print("no number")
            continue
    if choice == 2:
        name = input("Add name: ")
        number = (input("Add number: "))
        phone_book[name] = number
        print("ok!")
        #print(phone_book[name])
        
    
    
    if choice == 3:
        print("quitting...")
        break
    

